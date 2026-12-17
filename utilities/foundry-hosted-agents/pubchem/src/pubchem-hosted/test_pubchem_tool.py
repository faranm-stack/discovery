"""Offline tests for the PubChem function tool (no network, no Azure)."""
from pubchem_tool import lookup_compound

ETHANOL = {'PropertyTable': {'Properties': [{'CID': 702, 'MolecularFormula': 'C2H6O', 'ConnectivitySMILES': 'CCO'}]}}


def test_returns_first_row_and_quotes_identifier():
    seen = []
    row = lookup_compound('C C/O', 'smiles', fetch=lambda url: seen.append(url) or ETHANOL)
    assert row['CID'] == 702 and row['MolecularFormula'] == 'C2H6O'
    assert '/smiles/C%20C%2FO/property/' in seen[0]


def test_rejects_unknown_namespace_without_fetching():
    assert 'error' in lookup_compound('702', 'sql', fetch=lambda url: 1 / 0)


def test_lookup_failure_is_reported_not_raised():
    def boom(url):
        raise OSError('offline')
    assert lookup_compound('702', 'cid', fetch=boom) == {'error': 'PubChem lookup failed: OSError'}


def test_no_rows():
    assert lookup_compound('x', 'name', fetch=lambda url: {'PropertyTable': {'Properties': []}}) == {'error': 'no compound found'}
