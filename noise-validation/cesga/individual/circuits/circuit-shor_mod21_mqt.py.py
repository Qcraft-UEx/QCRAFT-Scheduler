from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(8, 'q')
creg_c = ClassicalRegister(8, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.h(qreg_q[0+0])
circuit.h(qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.h(qreg_q[0+3])
circuit.cx(qreg_q[0+0], qreg_q[0+4])
circuit.cx(qreg_q[0+1], qreg_q[0+5])
circuit.cx(qreg_q[0+2], qreg_q[0+6])
circuit.cx(qreg_q[0+3], qreg_q[0+7])
circuit.barrier(qreg_q)
circuit.h(qreg_q[0+0])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.h(qreg_q[0+1])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.h(qreg_q[0+2])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.h(qreg_q[0+3])
circuit.barrier(qreg_q)
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
