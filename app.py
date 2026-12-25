
import os
import gradio as gr

from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

# Initialize the quantum simulator
simulator = AerSimulator()


def generate_quantum_random_number():

    # Create an 8-qubit circuit
    qc = QuantumCircuit(8, 8)

    # Apply Hadamard gates
    qc.h(range(8))

    # Measure all qubits
    qc.measure(range(8), range(8))

    # Execute the circuit
    result = simulator.run(qc, shots=1).result()

    # Get the binary result
    counts = result.get_counts()
    binary = list(counts.keys())[0]

    # Convert binary to decimal
    decimal = int(binary, 2)

    return binary, decimal


def generate_numbers(total_numbers):

    total_numbers = int(total_numbers)

    if total_numbers < 1 or total_numbers > 100:
        return "Enter a number between 1 and 100."

    output = "S.No | Binary | Decimal\n"
    output += "-" * 35 + "\n"

    for i in range(total_numbers):

        binary, decimal = generate_quantum_random_number()

        output += f"{i+1} | {binary} | {decimal}\n"

    return output


# Create the Gradio interface
demo = gr.Interface(
    fn=generate_numbers,
    inputs=gr.Number(
        label="Number of random numbers",
        value=5
    ),
    outputs=gr.Textbox(
        label="Generated random numbers",
        lines=12
    ),
    title="Quantum Random Number Generator",
    description="Generate 8-bit random numbers using Qiskit."
)

# Start the application on Render
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)
