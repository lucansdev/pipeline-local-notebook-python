import papermill as pm
import os
import concurrent.futures
import time

NOTEBOOKS = [
    "pipeline_01.ipynb",
    "pipeline_02.ipynb"
]

OUTPUT_DIR = "./notebooks_executados/"

print(os.cpu_count())

def run_notebook(notebook_file):
    BASE_NAME = os.path.splitext(notebook_file)

    print("iniciando execução notebook")
    try:
        pm.execute_notebook(
            input_path= notebook_file,
            output_path=os.path.join(OUTPUT_DIR,f"{BASE_NAME[0]}_log.ipynb")
        )

        print("notebook executado com sucesso")
        return f"{notebook_file}: sucesso"
    except Exception as e:
        print(f"ocorreu um erro: {e}")


if __name__ == "__main__":
    start_time = time.time()


    with concurrent.futures.ProcessPoolExecutor(max_workers=os.cpu_count()) as executor:

        results = executor.map(run_notebook,NOTEBOOKS)

    for result in results:
        print(result)

    end_time = time.time()

    print(f"\nExecução paralela concluída em {end_time - start_time:.2f} segundos.")