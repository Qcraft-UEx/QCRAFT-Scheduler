from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(7, 'q')
creg_c = ClassicalRegister(7, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.h(qreg_q[0+0])
circuit.h(qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.h(qreg_q[0+3])
circuit.h(qreg_q[0+4])
circuit.h(qreg_q[0+5])
circuit.x(qreg_q[0+6])
circuit.cp(-7 * np.pi / 8, qreg_q[0+6], qreg_q[0+0])
circuit.swap(qreg_q[0+0], qreg_q[0+5])
circuit.h(qreg_q[0+0])
circuit.cp(np.pi / 4, qreg_q[0+6], qreg_q[0+1])
circuit.swap(qreg_q[0+1], qreg_q[0+4])
circuit.cp(-np.pi / 2, qreg_q[0+1], qreg_q[0+0])
circuit.h(qreg_q[0+1])
circuit.cp(np.pi / 2, qreg_q[0+6], qreg_q[0+2])
circuit.cp(np.pi, qreg_q[0+6], qreg_q[0+3])
circuit.swap(qreg_q[0+2], qreg_q[0+3])
circuit.cp(-np.pi / 4, qreg_q[0+2], qreg_q[0+0])
circuit.cp(-np.pi / 2, qreg_q[0+2], qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.cp(-np.pi / 8, qreg_q[0+3], qreg_q[0+0])
circuit.cp(-np.pi / 4, qreg_q[0+3], qreg_q[0+1])
circuit.cp(-np.pi / 2, qreg_q[0+3], qreg_q[0+2])
circuit.h(qreg_q[0+3])
circuit.cp(-np.pi / 16, qreg_q[0+4], qreg_q[0+0])
circuit.cp(-np.pi / 8, qreg_q[0+4], qreg_q[0+1])
circuit.cp(-np.pi / 4, qreg_q[0+4], qreg_q[0+2])
circuit.cp(-np.pi / 2, qreg_q[0+4], qreg_q[0+3])
circuit.h(qreg_q[0+4])
circuit.cp(-np.pi / 32, qreg_q[0+5], qreg_q[0+0])
circuit.cp(-np.pi / 16, qreg_q[0+5], qreg_q[0+1])
circuit.cp(-np.pi / 8, qreg_q[0+5], qreg_q[0+2])
circuit.cp(-np.pi / 4, qreg_q[0+5], qreg_q[0+3])
circuit.cp(-np.pi / 2, qreg_q[0+5], qreg_q[0+4])
circuit.h(qreg_q[0+5])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])
circuit.measure(qreg_q[0+4], creg_c[0+4])
circuit.measure(qreg_q[0+5], creg_c[0+5])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
