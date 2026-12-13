# Projeto MLOps com MLflow (Modo Simplificado sem Docker)

## Visão Geral

Este projeto tem como objetivo apresentar conceitos fundamentais de MLOps utilizando:

- MLflow
- Git e GitHub
- Jupyter Lab
- Versionamento de experimentos
- Registro de métricas e modelos
- Reprodutibilidade de pipelines de Machine Learning

Para ambientes onde não seja possível utilizar Docker Desktop ou WSL (por exemplo, computadores corporativos com restrições administrativas), será utilizada uma configuração simplificada baseada em:

- MLflow Local
- SQLite como backend
- Sistema de arquivos local para armazenamento de artefatos

Essa abordagem preserva os principais conceitos da disciplina sem exigir virtualização ou privilégios administrativos.

---

# Pré-requisitos

1. Conta no GitHub
2. VS Code instalado
3. Miniconda, Miniforge ou Anaconda instalado
4. Git instalado
5. Python 3.11

Docker e WSL não são necessários nesta modalidade.

---

# Fazer Fork e Clonar o Repositório

1. Acesse:

   https://github.com/weslleymoura/mlops

2. Clique em **Fork**

3. Clone o seu fork:

```bash
git clone git@github.com:SEU-USUARIO/mlops.git
cd mlops
```

ou

```bash
git clone https://github.com/SEU-USUARIO/mlops.git
cd mlops
```

---

# Criar e Ativar o Ambiente Conda

Criar ambiente:

```bash
conda create -n mlops-util-env python=3.11
```

Ativar ambiente:

```bash
conda activate mlops-util-env
```

Instalar dependências:

```bash
pip install -r requirements/requirements.txt
```

ou

```bash
conda install --file requirements/requirements_conda.txt
```

---

# Iniciando o MLflow Local

Criar diretórios para o projeto:

```bash
mkdir artifacts
```

Iniciar o servidor MLflow:

```bash
mlflow server ^
  --backend-store-uri sqlite:///mlflow.db ^
  --default-artifact-root ./artifacts ^
  --host 127.0.0.1 ^
  --port 5010
```

No Linux ou macOS:

```bash
mlflow server \
  --backend-store-uri sqlite:///mlflow.db \
  --default-artifact-root ./artifacts \
  --host 127.0.0.1 \
  --port 5010
```

---

# Abrir o Jupyter Lab

Ativar ambiente:

```bash
conda activate mlops-util-env
```

Iniciar:

```bash
jupyter lab
```

Abrir os notebooks localizados em:

```text
notebooks/
```

---

# Configurando o MLflow nos Notebooks

Utilizar:

```python
import mlflow

mlflow.set_tracking_uri("http://127.0.0.1:5010")
```

Exemplo de experimento:

```python
with mlflow.start_run():
    mlflow.log_param("modelo", "RandomForest")
    mlflow.log_metric("rmse", 3.25)
```

---

# Testar o Ambiente

Verificar se o servidor está ativo:

```bash
curl http://127.0.0.1:5010/health
```

ou simplesmente acessar:

```text
http://127.0.0.1:5010
```

---

# Serviços Disponíveis

## MLflow UI

```text
http://127.0.0.1:5010
```

Permite:

- visualizar experimentos;
- comparar execuções;
- registrar métricas;
- armazenar modelos;
- consultar artefatos.

---

# Estrutura dos Arquivos Gerados

Após a execução do projeto serão criados:

```text
mlflow.db
```

Banco SQLite do MLflow.

```text
artifacts/
```

Diretório onde serão armazenados:

- modelos treinados;
- gráficos;
- artefatos registrados pelo MLflow.

---

# Fluxo Recomendado

1. Desenvolver código no VS Code.
2. Executar notebooks no Jupyter Lab.
3. Registrar experimentos no MLflow.
4. Versionar o projeto com Git.
5. Enviar alterações ao GitHub.

Exemplo:

```bash
git add .
git commit -m "Adiciona experimento com XGBoost"
git push
```

---

# Dicas

- Faça commits frequentes.
- Utilize nomes claros para experimentos.
- Mantenha os notebooks versionados no GitHub.
- Utilize o MLflow para registrar métricas e parâmetros de treinamento.
- Evite armazenar arquivos temporários ou datasets muito grandes no repositório.

---

# Objetivos de Aprendizagem

Ao final desta atividade o aluno deverá ser capaz de:

- Utilizar Git e GitHub no desenvolvimento de projetos de Machine Learning.
- Registrar experimentos no MLflow.
- Rastrear parâmetros, métricas e artefatos.
- Garantir reprodutibilidade de resultados.
- Organizar projetos seguindo práticas de MLOps.

Esta configuração foi adaptada para ambientes com restrições administrativas, mantendo os conceitos essenciais da disciplina.