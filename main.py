from orchestrator.flow import process_input

if __name__ == "__main__":
    sample = '{"name": "Ayush Jha", "age": 22}'
    output = process_input(sample)
    print(output)