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
circuit.rx(3.141653504624132, qreg_q[0+0])
circuit.y(qreg_q[0+0])
circuit.rx(3.141617409443881, qreg_q[0+1])
circuit.y(qreg_q[0+1])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.rx(6.283245173763704, qreg_q[0+0])
circuit.y(qreg_q[0+0])
circuit.rx(6.283216860731434, qreg_q[0+2])
circuit.y(qreg_q[0+2])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.rx(2.9068995150273533e-07, qreg_q[0+1])
circuit.y(qreg_q[0+1])
circuit.rx(3.8216543619490615, qreg_q[0+3])
circuit.y(qreg_q[0+3])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.rx(3.141546360714775, qreg_q[0+2])
circuit.y(qreg_q[0+2])
circuit.rx(3.8216950344033918, qreg_q[0+3])
circuit.y(qreg_q[0+3])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
