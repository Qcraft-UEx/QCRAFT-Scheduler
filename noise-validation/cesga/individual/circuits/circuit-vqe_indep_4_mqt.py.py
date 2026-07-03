from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(4, 'q')
creg_c = ClassicalRegister(4, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.ry(2.2550838042508814, qreg_q[0+0])
circuit.ry(-0.00024211540731557916, qreg_q[0+1])
circuit.ry(1.6710237090859774, qreg_q[0+2])
circuit.ry(-2.4683764674701445, qreg_q[0+3])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.ry(0.05242096891171133, qreg_q[0+0])
circuit.ry(0.06725228443923906, qreg_q[0+1])
circuit.ry(0.15986425080312602, qreg_q[0+2])
circuit.ry(-0.12427572772829466, qreg_q[0+3])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.ry(-2.253454955203389, qreg_q[0+0])
circuit.ry(-3.099043494910433, qreg_q[0+1])
circuit.ry(1.5706098165320757, qreg_q[0+2])
circuit.ry(2.462214751559368, qreg_q[0+3])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2], qreg_q[0+3])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
