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
circuit.u(np.pi / 2, 0, 0, qreg_q[0+0])
circuit.u(np.pi / 2, 0, 0, qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.u(np.pi / 2, 0, 0, qreg_q[0+3])
circuit.h(qreg_q[0+4])
circuit.u(np.pi / 2, 0, 0, qreg_q[0+5])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+6])
circuit.cx(qreg_q[0+0], qreg_q[0+6])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+0])
circuit.cx(qreg_q[0+1], qreg_q[0+6])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+1])
circuit.cx(qreg_q[0+2], qreg_q[0+6])
circuit.h(qreg_q[0+2])
circuit.cx(qreg_q[0+3], qreg_q[0+6])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+3])
circuit.cx(qreg_q[0+4], qreg_q[0+6])
circuit.h(qreg_q[0+4])
circuit.cx(qreg_q[0+5], qreg_q[0+6])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+5])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2], qreg_q[0+3], qreg_q[0+4], qreg_q[0+5], qreg_q[0+6])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])
circuit.measure(qreg_q[0+4], creg_c[0+4])
circuit.measure(qreg_q[0+5], creg_c[0+5])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
