"""The PubChem lookup the hosted agent exposes to the model as a function tool.

Same data source as the catalog's agents/pubchem tool (PubChem PUG REST), reduced to one read-only call.
"""
import json
import urllib.parse
import urllib.request

PUG = 'https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound'
NAMESPACES = {'cid', 'name', 'smiles', 'inchikey'}
PROPERTIES = 'MolecularFormula,MolecularWeight,ConnectivitySMILES,IUPACName,InChIKey'

TOOL = {
    'type': 'function',
    'name': 'lookup_compound',
    'description': 'Look up one compound in PubChem and return its CID, molecular formula, molecular weight, '
                   'connectivity SMILES, IUPAC name and InChIKey.',
    'parameters': {
        'type': 'object',
        'properties': {
            'identifier': {'type': 'string', 'description': 'The CID, name, SMILES or InChIKey to look up.'},
            'namespace': {'type': 'string', 'enum': sorted(NAMESPACES),
                          'description': 'What kind of identifier this is.'},
        },
        'required': ['identifier', 'namespace'],
        'additionalProperties': False,
    },
}


def lookup_compound(identifier, namespace, fetch=None):
    """Return PubChem properties for one compound, or {'error': ...}. Never raises on bad input."""
    if namespace not in NAMESPACES:
        return {'error': f'namespace must be one of {sorted(NAMESPACES)}'}
    identifier = str(identifier).strip()
    if not identifier or len(identifier) > 500:
        return {'error': 'identifier must be 1-500 characters'}
    url = f'{PUG}/{namespace}/{urllib.parse.quote(identifier, safe="")}/property/{PROPERTIES}/JSON'
    try:
        data = (fetch or _get)(url)
        rows = data['PropertyTable']['Properties']
    except Exception as exc:  # noqa: BLE001 - the model gets a short reason instead of a crash
        return {'error': f'PubChem lookup failed: {type(exc).__name__}'}
    return rows[0] if rows else {'error': 'no compound found'}


def _get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'Accept': 'application/json'}), timeout=30) as r:
        return json.loads(r.read(1_000_000))
