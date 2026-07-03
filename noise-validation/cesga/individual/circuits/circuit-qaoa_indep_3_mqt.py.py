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
circuit.h(qreg_q[0+0])
circuit.h(qreg_q[0+1])
circuit.rzz(5.094008139994057, qreg_q[0+0], qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.rzz(5.094008139994057, qreg_q[0+0], qreg_q[0+2])
circuit.rx(-6.860310317223841, qreg_q[0+0])
circuit.rzz(5.094008139994057, qreg_q[0+1], qreg_q[0+2])
circuit.rx(-6.860310317223841, qreg_q[0+1])
circuit.rzz(-5.141522309483603, qreg_q[0+0], qreg_q[0+1])
circuit.rx(-6.860310317223841, qreg_q[0+2])
circuit.rzz(-5.141522309483603, qreg_q[0+0], qreg_q[0+2])
circuit.rx(8.165927224507852, qreg_q[0+0])
circuit.rzz(-5.141522309483603, qreg_q[0+1], qreg_q[0+2])
circuit.rx(8.165927224507852, qreg_q[0+1])
circuit.rx(8.165927224507852, qreg_q[0+2])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
