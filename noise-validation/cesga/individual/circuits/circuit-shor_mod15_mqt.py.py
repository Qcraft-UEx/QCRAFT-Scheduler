from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(5, 'q')
creg_c = ClassicalRegister(5, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.x(qreg_q[0+2])
circuit.x(qreg_q[0+3])
circuit.x(qreg_q[0+4])
circuit.x(qreg_q[0+1])
circuit.x(qreg_q[0+2])
circuit.x(qreg_q[0+3])
circuit.x(qreg_q[0+4])
circuit.cx(qreg_q[0+3], qreg_q[0+2])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.cx(qreg_q[0+3], qreg_q[0+2])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.cx(qreg_q[0+2], qreg_q[0+1])
circuit.cx(qreg_q[0+4], qreg_q[0+1])
circuit.cx(qreg_q[0+1], qreg_q[0+4])
circuit.cx(qreg_q[0+4], qreg_q[0+1])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+0])
circuit.measure(qreg_q[0+4], creg_c[0+4])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
