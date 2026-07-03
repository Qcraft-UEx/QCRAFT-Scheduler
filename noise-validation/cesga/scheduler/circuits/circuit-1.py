from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(20, 'q')
creg_c = ClassicalRegister(20, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
shots = 10000
# 20QBT_4CYC_8GN_1.0P2_0_vq.py
circuit.cx(qreg_q[0+10], qreg_q[0+16])
circuit.h(qreg_q[0+6])
circuit.cx(qreg_q[0+10], qreg_q[0+9])
circuit.y(qreg_q[0+9])
circuit.h(qreg_q[0+16])
circuit.y(qreg_q[0+9])
circuit.cx(qreg_q[0+4], qreg_q[0+10])
circuit.x(qreg_q[0+16])
circuit.measure(qreg_q[0+4], creg_c[0+4])
circuit.measure(qreg_q[0+6], creg_c[0+6])
circuit.measure(qreg_q[0+9], creg_c[0+9])
circuit.measure(qreg_q[0+10], creg_c[0+10])
circuit.measure(qreg_q[0+16], creg_c[0+16])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
