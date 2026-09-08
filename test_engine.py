import sys
sys.path.insert(0, 'operators')
sys.path.insert(0, 'src')

from operator_registry import OperatorRegistry, build_default_registry
from einstein_runner import EinsteinRunner

print('Loading registry...')
registry = build_default_registry()

print('Registered operators:')
for name in registry.manifest():
    print(f'  - {name}')

print()
print('Instantiating EinsteinRunner...')
runner = EinsteinRunner(registry, registry)

print()
print('Running Higgs+SUSY pipeline...')
result = runner.run_higgs_susy([1.0, 2.0, 3.0], [0.5, 1.0, 1.5])

print('Result keys:', list(result.keys()))
print('Nominal:    ', result['nominal'])
print()
print('ALL SYSTEMS GO')
