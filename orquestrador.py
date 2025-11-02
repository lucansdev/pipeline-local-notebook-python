import papermill as pm
import os

OUTPUT_DIR = "./notebooks_executados/"

try:
    print("executando primeior notebook")

    pm.execute_notebook(
        input_path = "pipeline_01.ipynb",
        output_path=os.path.join(OUTPUT_DIR,"pipeline_01_log.ipynb"),
        parameters=dict(
            input_data_path="train_dataset.csv",
            output_data_path= "teste/train_dataset_cleaned.csv"
        )
    )
    print("notebook 1 executado com sucesso")

    print("executando notebook 2")
    pm.execute_notebook(
        input_path="pipeline_02.ipynb",
        output_path=os.path.join(OUTPUT_DIR, "pipeline_02_log.ipynb"),
        parameters=dict(
            input_data_path="train_dataset.csv",
            output_data_path="teste/train_dataset_cleaned_02.csv"
        )
    )

    print("notebook 2 executado com sucesso")

except Exception as e:
    print(f" ocorreu um erro: {e}")