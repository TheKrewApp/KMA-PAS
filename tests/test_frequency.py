import pandas as pd
from kma_pas import freq_abs, freq_rel, load_rdata


def test_freq_abs_simple():
    """Test absolute frequency with simple integers."""
    data = load_rdata("data/Kojeni.RData")
    df = data['Kojeni']
    hoch = df['Hoch']
    assert isinstance(hoch, pd.Series)
    result = freq_abs(hoch)
    expected = {'dívka': 50, 'chlapec': 49}
    assert result == expected

def test_freq_rel_percentages():
    """Test relative frequency sums to 100%."""
    data = load_rdata("data/Kojeni.RData")
    df = data['Kojeni']
    hoch = df['Hoch']
    assert isinstance(hoch, pd.Series)
    result = freq_rel(hoch)
    expected = {'dívka': 50.51, 'chlapec': 49.49}
    assert result == expected
