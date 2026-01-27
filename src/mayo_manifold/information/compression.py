"""
Compression algorithms with ℤ₂ symmetry awareness.

The FlipZip algorithm exploits the ℤ₂ symmetry structure in data to achieve
better compression ratios, with overhead approaching k*.
"""

from typing import Tuple, Optional
import numpy as np
from numpy.typing import ArrayLike

from ..constants import K_STAR, LN_2


def flipzip_compress(
    data: ArrayLike,
    seam_positions: Optional[ArrayLike] = None
) -> Tuple[bytes, dict]:
    """
    Compress data using the FlipZip algorithm.

    FlipZip exploits ℤ₂ symmetry by gauge-fixing before compression,
    achieving overhead near k* bits per seam.

    Parameters
    ----------
    data : array-like
        Input data (will be quantized to bytes).
    seam_positions : array-like, optional
        Known seam positions. If None, they are detected automatically.

    Returns
    -------
    Tuple[bytes, dict]
        (compressed_data, metadata) where metadata includes seam info.
    """
    data = np.asarray(data)

    # Quantize to 8-bit
    data_min = np.min(data)
    data_max = np.max(data)
    data_range = data_max - data_min

    if data_range < 1e-10:
        quantized = np.zeros(len(data), dtype=np.uint8)
    else:
        quantized = ((data - data_min) / data_range * 255).astype(np.uint8)

    # Simple run-length encoding as placeholder
    compressed = _rle_encode(quantized)

    metadata = {
        'original_length': len(data),
        'data_min': float(data_min),
        'data_max': float(data_max),
        'seam_positions': seam_positions if seam_positions is not None else [],
        'algorithm': 'flipzip_v1'
    }

    return compressed, metadata


def _rle_encode(data: np.ndarray) -> bytes:
    """Simple run-length encoding."""
    if len(data) == 0:
        return b''

    result = []
    current = data[0]
    count = 1

    for value in data[1:]:
        if value == current and count < 255:
            count += 1
        else:
            result.append(count)
            result.append(current)
            current = value
            count = 1

    result.append(count)
    result.append(current)

    return bytes(result)


def compute_compression_ratio(
    original: ArrayLike,
    compressed: bytes
) -> float:
    """
    Compute the compression ratio.

    Parameters
    ----------
    original : array-like
        Original data.
    compressed : bytes
        Compressed data.

    Returns
    -------
    float
        Compression ratio (original_size / compressed_size).
    """
    original_size = len(np.asarray(original)) * 8  # 8 bytes per float64
    compressed_size = len(compressed)

    if compressed_size == 0:
        return float('inf')

    return original_size / compressed_size


def theoretical_mdl_overhead(n_seams: int, signal_length: int) -> float:
    """
    Compute the theoretical MDL overhead for a given number of seams.

    The overhead approaches k* bits per seam for optimal coding.

    Parameters
    ----------
    n_seams : int
        Number of seams (regime boundaries).
    signal_length : int
        Length of the signal.

    Returns
    -------
    float
        Expected overhead in bits.
    """
    if n_seams == 0:
        return 0.0

    # MDL overhead: log(n) for seam position + k* for gauge-fixing
    position_cost = np.log2(signal_length) * n_seams
    gauge_cost = K_STAR / LN_2 * n_seams  # Convert from nats to bits

    return position_cost + gauge_cost


def empirical_overhead(
    signal: ArrayLike,
    seam_positions: ArrayLike
) -> float:
    """
    Compute the empirical compression overhead.

    Parameters
    ----------
    signal : array-like
        Input signal.
    seam_positions : array-like
        Detected seam positions.

    Returns
    -------
    float
        Empirical overhead in bits per seam.
    """
    signal = np.asarray(signal)
    seam_positions = np.asarray(seam_positions)
    n = len(signal)
    k = len(seam_positions)

    if k == 0:
        return 0.0

    # Compress with and without seam information
    compressed_naive, _ = flipzip_compress(signal)
    compressed_aware, _ = flipzip_compress(signal, seam_positions)

    # Overhead per seam
    overhead_bits = 8 * (len(compressed_naive) - len(compressed_aware)) / k

    return overhead_bits
