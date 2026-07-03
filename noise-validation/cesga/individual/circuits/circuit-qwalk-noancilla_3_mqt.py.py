from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(3, 'q')
creg_c = ClassicalRegister(3, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.h(qreg_q[0+2])
circuit.ccx(qreg_q[0+2], qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.x(qreg_q[0+1])
circuit.x(qreg_q[0+2])
circuit.ccx(qreg_q[0+2], qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.x(qreg_q[0+1])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+2])
circuit.ccx(qreg_q[0+2], qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.x(qreg_q[0+1])
circuit.x(qreg_q[0+2])
circuit.ccx(qreg_q[0+2], qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.x(qreg_q[0+1])
circuit.u(np.pi / 2, -np.pi, -np.pi, qreg_q[0+2])
circuit.ccx(qreg_q[0+2], qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.x(qreg_q[0+1])
circuit.x(qreg_q[0+2])
circuit.ccx(qreg_q[0+2], qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.x(qreg_q[0+1])
circuit.x(qreg_q[0+2])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
