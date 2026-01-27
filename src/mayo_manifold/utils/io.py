"""
Input/output utilities for saving and loading results.
"""

from typing import Dict, Any, Optional, Union
from pathlib import Path
import json
import numpy as np
from numpy.typing import ArrayLike


class NumpyEncoder(json.JSONEncoder):
    """JSON encoder that handles numpy arrays."""

    def default(self, obj):
        if isinstance(obj, np.ndarray):
            return {'__numpy__': True, 'data': obj.tolist(), 'dtype': str(obj.dtype)}
        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return float(obj)
        if isinstance(obj, complex):
            return {'__complex__': True, 'real': obj.real, 'imag': obj.imag}
        return super().default(obj)


def numpy_decoder(obj: Dict) -> Any:
    """Decode numpy arrays from JSON."""
    if '__numpy__' in obj:
        return np.array(obj['data'], dtype=obj['dtype'])
    if '__complex__' in obj:
        return complex(obj['real'], obj['imag'])
    return obj


def save_results(
    results: Dict[str, Any],
    filepath: Union[str, Path],
    format: str = "json"
) -> None:
    """
    Save results to a file.

    Parameters
    ----------
    results : dict
        Results dictionary.
    filepath : str or Path
        Output file path.
    format : str, optional
        Output format: "json" or "npz".
    """
    filepath = Path(filepath)
    filepath.parent.mkdir(parents=True, exist_ok=True)

    if format == "json":
        with open(filepath, 'w') as f:
            json.dump(results, f, cls=NumpyEncoder, indent=2)
    elif format == "npz":
        # Separate arrays from other data
        arrays = {}
        metadata = {}
        for key, value in results.items():
            if isinstance(value, np.ndarray):
                arrays[key] = value
            else:
                metadata[key] = value

        arrays['__metadata__'] = np.array([json.dumps(metadata, cls=NumpyEncoder)])
        np.savez_compressed(filepath, **arrays)
    else:
        raise ValueError(f"Unknown format: {format}")


def load_results(
    filepath: Union[str, Path],
    format: Optional[str] = None
) -> Dict[str, Any]:
    """
    Load results from a file.

    Parameters
    ----------
    filepath : str or Path
        Input file path.
    format : str, optional
        File format. If None, inferred from extension.

    Returns
    -------
    dict
        Loaded results.
    """
    filepath = Path(filepath)

    if format is None:
        format = filepath.suffix.lstrip('.')

    if format == "json":
        with open(filepath, 'r') as f:
            return json.load(f, object_hook=numpy_decoder)
    elif format in ("npz", "npy"):
        data = dict(np.load(filepath, allow_pickle=True))

        if '__metadata__' in data:
            metadata = json.loads(str(data.pop('__metadata__')[0]), object_hook=numpy_decoder)
            data.update(metadata)

        return data
    else:
        raise ValueError(f"Unknown format: {format}")


def export_for_latex(
    data: Dict[str, Any],
    filepath: Union[str, Path],
    precision: int = 4
) -> None:
    """
    Export results in a LaTeX-friendly format.

    Parameters
    ----------
    data : dict
        Data to export.
    filepath : str or Path
        Output file path (.tex).
    precision : int, optional
        Number of decimal places.
    """
    filepath = Path(filepath)

    lines = [
        "% Auto-generated data file",
        "% Do not edit manually",
        ""
    ]

    for key, value in data.items():
        # Sanitize key for LaTeX
        latex_key = key.replace('_', '')

        if isinstance(value, (int, float, np.integer, np.floating)):
            lines.append(f"\\newcommand{{\\{latex_key}}}{{{value:.{precision}f}}}")
        elif isinstance(value, str):
            lines.append(f"\\newcommand{{\\{latex_key}}}{{{value}}}")
        elif isinstance(value, np.ndarray) and value.ndim == 1:
            # Export as comma-separated for pgfplots
            values_str = ', '.join([f'{v:.{precision}f}' for v in value[:100]])  # Limit length
            lines.append(f"% {latex_key}: {values_str}")

    with open(filepath, 'w') as f:
        f.write('\n'.join(lines))


def create_data_table(
    columns: Dict[str, ArrayLike],
    filepath: Union[str, Path],
    format: str = "csv"
) -> None:
    """
    Create a data table file.

    Parameters
    ----------
    columns : dict
        Dictionary mapping column names to arrays.
    filepath : str or Path
        Output file path.
    format : str, optional
        Output format: "csv" or "tsv".
    """
    filepath = Path(filepath)

    # Ensure all columns have same length
    lengths = [len(v) for v in columns.values()]
    if len(set(lengths)) > 1:
        raise ValueError("All columns must have the same length")

    delimiter = ',' if format == 'csv' else '\t'

    with open(filepath, 'w') as f:
        # Header
        f.write(delimiter.join(columns.keys()) + '\n')

        # Data
        n_rows = lengths[0]
        for i in range(n_rows):
            row = [str(col[i]) for col in columns.values()]
            f.write(delimiter.join(row) + '\n')
