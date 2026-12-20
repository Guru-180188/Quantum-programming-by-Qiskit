from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

qc = QuantumCircuit(2,2)
qc.h(0)
qc.measure(0,0)
print(qc.draw())

sim = AerSimulator()
result = sim.run(qc,shots=1000).result()
counts = result.get_counts(qc)
print(counts)

plot_histogram(counts)
