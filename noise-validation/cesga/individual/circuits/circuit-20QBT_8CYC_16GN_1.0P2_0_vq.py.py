from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(20, 'q')
creg_c = ClassicalRegister(20, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.cx(qreg_q[0+0], qreg_q[0+13])
circuit.cx(qreg_q[0+17], qreg_q[0+18])
circuit.t(qreg_q[0+10])
circuit.x(qreg_q[0+9])
circuit.cx(qreg_q[0+13], qreg_q[0+2])
circuit.cx(qreg_q[0+19], qreg_q[0+0])
circuit.z(qreg_q[0+13])
circuit.cx(qreg_q[0+13], qreg_q[0+12])
circuit.y(qreg_q[0+12])
circuit.h(qreg_q[0+12])
circuit.cx(qreg_q[0+14], qreg_q[0+9])
circuit.cx(qreg_q[0+19], qreg_q[0+10])
circuit.y(qreg_q[0+12])
circuit.h(qreg_q[0+11])
circuit.cx(qreg_q[0+12], qreg_q[0+13])
circuit.cx(qreg_q[0+14], qreg_q[0+6])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+6], creg_c[0+6])
circuit.measure(qreg_q[0+9], creg_c[0+9])
circuit.measure(qreg_q[0+10], creg_c[0+10])
circuit.measure(qreg_q[0+11], creg_c[0+11])
circuit.measure(qreg_q[0+12], creg_c[0+12])
circuit.measure(qreg_q[0+13], creg_c[0+13])
circuit.measure(qreg_q[0+14], creg_c[0+14])
circuit.measure(qreg_q[0+17], creg_c[0+17])
circuit.measure(qreg_q[0+18], creg_c[0+18])
circuit.measure(qreg_q[0+19], creg_c[0+19])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
