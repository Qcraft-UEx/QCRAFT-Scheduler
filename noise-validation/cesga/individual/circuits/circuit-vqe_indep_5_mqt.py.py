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
circuit.ry(-2.399967605019755, qreg_q[0+0])
circuit.ry(-0.003596948684433063, qreg_q[0+1])
circuit.ry(2.314018886718823, qreg_q[0+2])
circuit.ry(-0.10853420674224268, qreg_q[0+3])
circuit.ry(2.345026373859055, qreg_q[0+4])
circuit.cx(qreg_q[0+3], qreg_q[0+4])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.ry(0.9240833542270186, qreg_q[0+0])
circuit.ry(-1.0994127158439237, qreg_q[0+1])
circuit.ry(-1.655777277088476, qreg_q[0+2])
circuit.ry(-1.6856866830091894, qreg_q[0+3])
circuit.ry(-0.7725696035849275, qreg_q[0+4])
circuit.cx(qreg_q[0+3], qreg_q[0+4])
circuit.cx(qreg_q[0+2], qreg_q[0+3])
circuit.cx(qreg_q[0+1], qreg_q[0+2])
circuit.cx(qreg_q[0+0], qreg_q[0+1])
circuit.ry(2.03112411886031, qreg_q[0+0])
circuit.ry(2.4246203197554133, qreg_q[0+1])
circuit.ry(1.5673757927308016, qreg_q[0+2])
circuit.ry(-2.8076832584951785, qreg_q[0+3])
circuit.ry(-1.6463357401948455, qreg_q[0+4])
circuit.barrier(qreg_q[0+0], qreg_q[0+1], qreg_q[0+2], qreg_q[0+3], qreg_q[0+4])
circuit.measure(qreg_q[0+0], creg_c[0+0])
circuit.measure(qreg_q[0+1], creg_c[0+1])
circuit.measure(qreg_q[0+2], creg_c[0+2])
circuit.measure(qreg_q[0+3], creg_c[0+3])
circuit.measure(qreg_q[0+4], creg_c[0+4])


c = transpile(circuit, backend, optimization_level=2)

job = backend.run(c, shots=shots)
print(job.result().get_counts())
