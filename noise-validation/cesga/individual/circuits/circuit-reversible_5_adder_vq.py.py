from qiskit import transpile
from qiskit_aer import AerSimulator
backend=AerSimulator()
shots=10000

from qiskit.circuit.library import MCXGate, MCMT, XGate, YGate, ZGate
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
import numpy as np
from numpy import pi
qreg_q = QuantumRegister(11, 'q')
creg_c = ClassicalRegister(11, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)
circuit.cx(qreg_q[0+3], qreg_q[0+2])
circuit.cx(qreg_q[0+5], qreg_q[0+4])
circuit.cx(qreg_q[0+7], qreg_q[0+6])
circuit.cx(qreg_q[0+9], qreg_q[0+8])
circuit.cx(qreg_q[0+9], qreg_q[0+10])
circuit.cx(qreg_q[0+7], qreg_q[0+9])
circuit.cx(qreg_q[0+5], qreg_q[0+7])
circuit.cx(qreg_q[0+3], qreg_q[0+5])
circuit.ccx(qreg_q[0+0], qreg_q[0+1], qreg_q[0+3])
circuit.ccx(qreg_q[0+2], qreg_q[0+3], qreg_q[0+5])
circuit.ccx(qreg_q[0+4], qreg_q[0+5], qreg_q[0+7])
circuit.ccx(qreg_q[0+6], qreg_q[0+7], qreg_q[0+9])
circuit.ccx(qreg_q[0+8], qreg_q[0+9], qreg_q[0+10])
circuit.cx(qreg_q[0+9], qreg_q[0+8])
circuit.ccx(qreg_q[0+6], qreg_q[0+7], qreg_q[0+9])
circuit.cx(qreg_q[0+7], qreg_q[0+6])
circuit.ccx(qreg_q[0+4], qreg_q[0+5], qreg_q[0+7])
circuit.cx(qreg_q[0+5], qreg_q[0+4])
circuit.ccx(qreg_q[0+2], qreg_q[0+3], qreg_q[0+5])
circuit.cx(qreg_q[0+3], qreg_q[0+2])
circuit.ccx(qreg_q[0+0], qreg_q[0+1], qreg_q[0+3])
circuit.cx(qreg_q[0+3], qreg_q[0+5])
circuit.cx(qreg_q[0+5], qreg_q[0+7])
circuit.cx(qreg_q[0+7], qreg_q[0+9])
circuit.cx(qreg_q[0+1], qreg_q[0+0])
circuit.cx(qreg_q[0+3], qreg_q[0+2])
circuit.cx(qreg_q[0+5], qreg_q[0+4])
circuit.cx(qreg_q[0+7], qreg_q[0+6])
circuit.cx(qreg_q[0+9], qreg_q[0+8])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+4])
circuit.measure(qreg_q[0+5], creg_c[0+5])
circuit.measure(qreg_q[0+6], creg_c[0+6])
circuit.measure(qreg_q[0+7], creg_c[0+7])
circuit.measure(qreg_q[0+8], creg_c[0+8])
circuit.measure(qreg_q[0+9], creg_c[0+9])
circuit.measure(qreg_q[0+10], creg_c[0+10])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
