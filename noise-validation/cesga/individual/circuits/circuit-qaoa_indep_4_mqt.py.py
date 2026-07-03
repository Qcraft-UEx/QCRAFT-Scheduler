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
circuit.h(qreg_q[0+0])
circuit.h(qreg_q[0+1])
circuit.rzz(-4.712387194486129, qreg_q[0+0], qreg_q[0+1])
circuit.h(qreg_q[0+2])
circuit.rzz(-4.712387194486129, qreg_q[0+0], qreg_q[0+2])
circuit.rx(8.63937561261258, qreg_q[0+0])
circuit.h(qreg_q[0+3])
circuit.rzz(-4.712387194486129, qreg_q[0+1], qreg_q[0+3])
circuit.rx(8.63937561261258, qreg_q[0+1])
circuit.rzz(0.785393361472697, qreg_q[0+0], qreg_q[0+1])
circuit.rzz(-4.712387194486129, qreg_q[0+2], qreg_q[0+3])
circuit.rx(8.63937561261258, qreg_q[0+2])
circuit.rzz(0.785393361472697, qreg_q[0+0], qreg_q[0+2])
circuit.rx(4.712387043046583, qreg_q[0+0])
circuit.rx(8.63937561261258, qreg_q[0+3])
circuit.rzz(0.785393361472697, qreg_q[0+1], qreg_q[0+3])
circuit.rx(4.712387043046583, qreg_q[0+1])
circuit.rzz(0.785393361472697, qreg_q[0+2], qreg_q[0+3])
circuit.rx(4.712387043046583, qreg_q[0+2])
circuit.rx(4.712387043046583, qreg_q[0+3])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2], qreg_q[0+3])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
