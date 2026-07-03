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
circuit.h(qreg_q[0+0])
circuit.h(qreg_q[0+1])
circuit.rzz(-1.930004982171882, qreg_q[0+0], qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.rzz(-1.930004982171882, qreg_q[0+0], qreg_q[0+2])
circuit.rx(-2.6436411784439646, qreg_q[0+0])
circuit.h(qreg_q[0+3])
circuit.rzz(-1.930004982171882, qreg_q[0+1], qreg_q[0+3])
circuit.rx(-2.6436411784439646, qreg_q[0+1])
circuit.rzz(-3.639726195721819, qreg_q[0+0], qreg_q[0+1])
circuit.h(qreg_q[0+4])
circuit.rzz(-1.930004982171882, qreg_q[0+2], qreg_q[0+4])
circuit.rx(-2.6436411784439646, qreg_q[0+2])
circuit.rzz(-3.639726195721819, qreg_q[0+0], qreg_q[0+2])
circuit.rx(1.9303385045328598, qreg_q[0+0])
circuit.rzz(-1.930004982171882, qreg_q[0+3], qreg_q[0+4])
circuit.rx(-2.6436411784439646, qreg_q[0+3])
circuit.rzz(-3.639726195721819, qreg_q[0+1], qreg_q[0+3])
circuit.rx(1.9303385045328598, qreg_q[0+1])
circuit.rx(-2.6436411784439646, qreg_q[0+4])
circuit.rzz(-3.639726195721819, qreg_q[0+2], qreg_q[0+4])
circuit.rx(1.9303385045328598, qreg_q[0+2])
circuit.rzz(-3.639726195721819, qreg_q[0+3], qreg_q[0+4])
circuit.rx(1.9303385045328598, qreg_q[0+3])
circuit.rx(1.9303385045328598, qreg_q[0+4])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2], qreg_q[0+3], qreg_q[0+4])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])
circuit.measure(qreg_q[0+4], creg_c[0+4])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
