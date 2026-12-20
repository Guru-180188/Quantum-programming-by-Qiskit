from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

qc = QuantumCircuit(2,2)  #two qubits and two classicalbits
qc.h(0)
qc.measure(0,0)
print(qc.draw())

sim = AerSimulator()
result = sim.run(qc,shots=1000).result()
counts = result.get_counts(qc)
print(counts)