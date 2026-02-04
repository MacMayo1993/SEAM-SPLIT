"""
Input/output utilities for data loading and results export.
"""

import numpy as np
import pandas as pd
import json
from pathlib import Path
from typing import Dict, List, Optional, Any
import warnings


def load_time_series(
    filepath: str,
    format: str = 'auto',
    **kwargs
) -> np.ndarray:
    """
    Load time series from various file formats.

    Parameters
    ----------
    filepath : str
        Path to data file
    format : str
        'csv', 'npy', 'txt', or 'auto' (infer from extension)
    **kwargs
        Additional arguments passed to loader

    Returns
    -------
    data : np.ndarray
        Time series data

    Examples
    --------
    >>> data = load_time_series('signal.csv', column='value')
    >>> data = load_time_series('signal.npy')
    """
    filepath = Path(filepath)

    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    # Infer format
    if format == 'auto':
        format = filepath.suffix[1:]  # Remove '.'

    if format == 'csv':
        df = pd.read_csv(filepath, **kwargs)
        # Try to find data column
        if 'column' in kwargs:
            data = df[kwargs['column']].values
        elif 'value' in df.columns:
            data = df['value'].values
        else:
            data = df.iloc[:, 0].values

    elif format == 'npy':
        data = np.load(filepath, **kwargs)

    elif format == 'npz':
        loaded = np.load(filepath, **kwargs)
        # Get first array
        data = loaded[loaded.files[0]]

    elif format == 'txt':
        data = np.loadtxt(filepath, **kwargs)

    else:
        raise ValueError(f"Unsupported format: {format}")

    return np.asarray(data, dtype=float)


def save_results(
    results: Dict[str, Any],
    output_dir: str,
    prefix: str = 'mayo_results',
    formats: List[str] = ['csv', 'json']
):
    """
    Save analysis results in multiple formats.

    Parameters
    ----------
    results : dict
        Results dictionary containing:
        - 'alphas': np.ndarray
        - 'seams': np.ndarray
        - 'statistics': dict
        - etc.
    output_dir : str
        Output directory
    prefix : str
        Filename prefix
    formats : list of str
        Output formats ('csv', 'json', 'npy')

    Examples
    --------
    >>> results = {
    ...     'alphas': alphas,
    ...     'seams': seams,
    ...     'statistics': stats
    ... }
    >>> save_results(results, './output', prefix='experiment1')
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # CSV: tabular data
    if 'csv' in formats and 'alphas' in results:
        df = pd.DataFrame({
            'seam_index': results.get('seams', range(len(results['alphas']))),
            'alpha_plus': results['alphas'],
        })

        # Add other columns if present
        for key in ['dataset', 'domain', 'N']:
            if key in results and len(results[key]) == len(results['alphas']):
                df[key] = results[key]

        csv_path = output_dir / f'{prefix}.csv'
        df.to_csv(csv_path, index=False)
        print(f"Saved: {csv_path}")

    # JSON: statistics and metadata
    if 'json' in formats:
        # Convert numpy types to Python types
        json_data = {}
        for key, value in results.items():
            if isinstance(value, np.ndarray):
                json_data[key] = value.tolist()
            elif isinstance(value, (np.integer, np.floating)):
                json_data[key] = float(value)
            elif isinstance(value, dict):
                json_data[key] = {
                    k: (v.tolist() if isinstance(v, np.ndarray) else
                        float(v) if isinstance(v, (np.integer, np.floating)) else v)
                    for k, v in value.items()
                }
            else:
                json_data[key] = value

        json_path = output_dir / f'{prefix}.json'
        with open(json_path, 'w') as f:
            json.dump(json_data, f, indent=2)
        print(f"Saved: {json_path}")

    # NPY: raw arrays
    if 'npy' in formats and 'alphas' in results:
        npy_path = output_dir / f'{prefix}_alphas.npy'
        np.save(npy_path, results['alphas'])
        print(f"Saved: {npy_path}")


def export_for_paper(
    figures: Dict[str, Any],
    tables: Dict[str, pd.DataFrame],
    output_dir: str,
    paper_name: str = 'mayo_paper'
):
    """
    Export figures and tables in paper-ready formats.

    Parameters
    ----------
    figures : dict
        {name: matplotlib.Figure} pairs
    tables : dict
        {name: pandas.DataFrame} pairs
    output_dir : str
        Output directory
    paper_name : str
        Paper identifier

    Examples
    --------
    >>> figures = {'figure1': fig1, 'figure2': fig2}
    >>> tables = {'table1': df1}
    >>> export_for_paper(figures, tables, './paper/figures')
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Save figures in PDF and PNG
    for name, fig in figures.items():
        # PDF for LaTeX
        pdf_path = output_dir / f'{paper_name}_{name}.pdf'
        fig.savefig(pdf_path, format='pdf', dpi=300, bbox_inches='tight')

        # PNG for presentations
        png_path = output_dir / f'{paper_name}_{name}.png'
        fig.savefig(png_path, format='png', dpi=300, bbox_inches='tight')

        print(f"Exported: {name} (PDF + PNG)")

    # Save tables as LaTeX
    for name, df in tables.items():
        tex_path = output_dir / f'{paper_name}_{name}.tex'
        df.to_latex(tex_path, index=False, escape=False)
        print(f"Exported: {name} (LaTeX)")

    print(f"\nAll exports complete: {output_dir}")


def create_data_manifest(
    data_dir: str,
    output_file: str = 'DATA_MANIFEST.json'
):
    """
    Create manifest of all datasets in directory.

    Parameters
    ----------
    data_dir : str
        Data directory to scan
    output_file : str
        Output manifest filename
    """
    data_dir = Path(data_dir)

    manifest = {
        'created': pd.Timestamp.now().isoformat(),
        'data_dir': str(data_dir),
        'datasets': []
    }

    for filepath in data_dir.rglob('*'):
        if filepath.is_file() and filepath.suffix in ['.csv', '.npy', '.txt']:
            try:
                data = load_time_series(str(filepath))

                manifest['datasets'].append({
                    'filename': filepath.name,
                    'path': str(filepath.relative_to(data_dir)),
                    'format': filepath.suffix[1:],
                    'size': len(data),
                    'mean': float(np.mean(data)),
                    'std': float(np.std(data)),
                })
            except Exception as e:
                warnings.warn(f"Could not load {filepath}: {e}")

    manifest_path = data_dir / output_file
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f"Created manifest: {manifest_path}")
    print(f"  Found {len(manifest['datasets'])} datasets")
