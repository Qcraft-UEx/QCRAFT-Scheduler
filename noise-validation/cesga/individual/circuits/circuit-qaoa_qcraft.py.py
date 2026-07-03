from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(2, 'q')
creg_c = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.rx(0.5, qreg_q[0+0])
circuit.rx(0.5, qreg_q[0+1])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.rx(0.5, qreg_q[0+1])
circuit.rx(0.5, qreg_q[0+0])
circuit.rx(0.5, qreg_q[0+1])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.rx(0.5, qreg_q[0+0])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
