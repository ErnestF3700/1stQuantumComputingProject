from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
from qiskit import transpile
import matplotlib.pyplot as plt 

def oracle_mark_11(num_qubits: int) -> QuantumCircuit:
    
    
    qc_oracle = QuantumCircuit(num_qubits)
    qc_oracle.cz(0,1)
    return qc_oracle

def diffusion_operator(num_qubits: int) -> QuantumCircuit:
    
    qc_diff = QuantumCircuit(num_qubits)
    for q in range(num_qubits):
        qc_diff.h(q)
        
    for q in range(num_qubits):
        qc_diff.x(q)
    
    qc_diff.h(num_qubits -1)
    qc_diff.cx(0,1)
    qc_diff.h(num_qubits -1)
    
    for q in range(num_qubits):
        qc_diff.x(q)
        
    for q in range(num_qubits):
        qc_diff.h(q)
        
    return qc_diff

def build_grover_circuit(num_qubits: int, iterations: int =1) -> QuantumCircuit:
    qc = QuantumCircuit(num_qubits, num_qubits)
    
    #1. inicjalizacja w super pozycji (H na wszystkich qubitach)
    for q in range(num_qubits):
        qc.h(q)
        
    #2. iteracja Grovera: oracle + dyfuzja
    for _ in range(iterations):
        qc.compose(oracle_mark_11(num_qubits), range(num_qubits), inplace=True)
        qc.compose(diffusion_operator(num_qubits), range(num_qubits), inplace=True)
        
    #3. Pomiary
    qc.measure(range(num_qubits), range(num_qubits))
    return qc


def run_and_plot(qc: QuantumCircuit, shots: int = 1000):
    
    #uruchamia obówd w symulatorze i rysuje histogram wyników.
    simulator = AerSimulator()
    compiled_circuit = transpile(qc, simulator)
    result = simulator.run(compiled_circuit, shots=shots).result()
    counts = result.get_counts()
    
    
    print("wynik pomiarów")
    for bitstring, count in counts.items():
            print(f"{bitstring}: {count}")
            
    plot_histogram(counts)
    plt.title("Rozkład wyników - algorytm Grovera")
    plt.show()
    
def main():
    num_qubits = 2
    iterations = 1
    
    qc = build_grover_circuit(num_qubits, iterations)
    print("obwód algorytmu Grovera:")

    run_and_plot(qc, shots=1024)
    
    
if __name__ == "__main__":
    main()    