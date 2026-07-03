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
circuit.u(1.4368347742816616, 1.563280899135842, -np.pi, qreg_q[0+0])
circuit.u(0.13038834331032637, 3.1322119352256292, 0, qreg_q[0+1])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.u(2.301856027570534, -1.7291536732871133, -np.pi, qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+2])
circuit.u(1.2444656817555668, 0.5550554224571163, 0, qreg_q[0+0])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.u(1.5046299106322627, 1.1646500873100205, -np.pi, qreg_q[0+1])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.u(1.062554723574571, -0.2928382424047804, 0, qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+2])
circuit.u(0.02480768898038398, -2.434570523812673, 0, qreg_q[0+0])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.u(3.0649864034230183, 1.3933297522764283, -np.pi, qreg_q[0+1])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.u(1.1773372206208805, -1.3076812305427237, -np.pi, qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+2])
circuit.u(0.5166404252966228, -2.248311899378857, -np.pi, qreg_q[0+0])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.u(1.793373244068875, -0.7958234754631421, -np.pi, qreg_q[0+1])
circuit.u(2.8742785055981956, 1.0941137716709264, -np.pi, qreg_q[0+2])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
