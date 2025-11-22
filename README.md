# Inteli - Institute of Technology and Leadership

<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="assets/inteli.png" alt="Inteli - Institute of Technology and Leadership" border="0"></a>
</p>

# UAI - You with AI

## Signal Oracle

## Team Members: 
- <a href="https://www.linkedin.com/in/eduardooliveiralucio?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app/">Eduardo Lucio</a>
- <a href="https://www.linkedin.com/in/gabriel-mutter-de-souza-066822377?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app">Gabriel Souza</a>
- <a href="https://www.linkedin.com/in/lorenzo-ferrari-aggio?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app">Lorenzo Aggio</a> 
- <a href="https://www.linkedin.com/in/mariaeduardaoliveiraa/">Maria Eduarda Oliveira</a> 
- <a href="https://fr.linkedin.com/in/no%C3%A9mie-l%C3%AA-36530a358">Noémie LÊ</a>
- <a href="https://www.linkedin.com/in/rebeca-namura-sbroglio-0a85ba358?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app">Rebeca Sbroglio</a> 
- <a href="https://www.linkedin.com/in/sara-sbardelotto">Sara Sbardelotto</a>
- <a href="https://www.linkedin.com/in/yudi-omaki?trk=contact-info">Yudi Omaki</a>

## Faculty:
### Supervisor 
- <a href="https://www.linkedin.com/in/juliastateri/?locale=pt_BR">Julia Stateri</a>
### Instructors
- <a href="https://www.linkedin.com/in/bruna-mayer/">Bruna Mayer Costa</a>
- <a href="https://www.linkedin.com/in/egondaxbacher/?locale=pt_BR">Egon Daxbacher</a> 
- <a href="https://www.linkedin.com/in/filipe-gon%C3%A7alves-08a55015b/?originalSubdomain=br">Filipe Gonçalves</a> 
- <a href="https://www.linkedin.com/in/henrique-mohallem-paiva-6854b460/?originalSubdomain=br">Henrique Paiva</a>
- <a href="https://www.linkedin.com/in/thaisneubauer/">Thais Neubauer</a> 

## 📝 Description

UAI – You with AI is a predictive model developed by the Signal Oracle group at Inteli for Fadel, a prominent logistics company that faces significant operational challenges due to high fleet-related expenses, particularly fleet maintenance costs, which account for approximately 40% of total expenditures. Currently, the process of identifying failing parts and determining the necessity of repairs is both time-consuming and expensive, leading to inefficient decision-making and prolonged vehicle downtime. This directly reduces vehicle availability, which has a critical impact on the company’s revenue.

Fadel’s fleet currently relies on conventional, often reactive maintenance triggers for part replacements. There is also uncertainty regarding the real necessity for component replacements and the best timing for preventive service. With vehicles typically leased and used for up to 10 years, it is crucial to extend their operational lifespan while keeping costs down.

To address these challenges, the UAI project aims to implement an innovative predictive model to enable Fadel to make data-driven decisions and optimize maintenance scheduling. The core solution employs advanced analytics and machine learning to forecast part failures before they happen, allowing maintenance to shift from reactive to proactive and preventive. The model’s goal is to analyze part quality, durability, and delivery speed across different branches, helping Fadel maximize fleet efficiency and minimize unnecessary costs.

<b>Link to demo video:</b> <a href="https://youtu.be/2WGrmsDf9wI?si=gvS8j204qmJHnrbX">Clik here to watch the video</a>

## 📁 Project Structure

Explanation of project root main folders and files:

- <b>readme.md</b>: this file serves as a general guide and explanation of the project (the one you're reading now).

- <b>assets</b>: contains all images and media used in the notebooks and documentation.

- <b>documents</b>: contains all project-related documents are stored here.

- <b>notebooks</b>: contains all Jupyter Notebooks created for project development.

## 💻 Running the Project

To run this project, you can choose between running it **locally in VS Code** or using **Google Colab**. The project is organized into `.ipynb` notebooks, which contain the entire workflow (data cleaning, model training, and evaluation).  

### 🔹 Running Locally (VS Code + Python)
1. **Install Python**  
   - Make sure Python is installed on your machine (recommended version: up to **3.10**, since the project uses `pycaret`, which has compatibility issues with higher versions).  
   - [Download Python here](https://www.python.org/downloads/).  

2. **Clone or Download the Repository**  
   - Open the project folder in **VS Code**.  

3. **Database Requirement**  
   - Place the dataset file `SERVICE_ORDER_BASE.csv` in the project folder.  
   - This file must be loaded as `df` inside the notebooks, as already defined in the code.  

4. **Install Dependencies**  
   - Run the following command in the terminal to install all required libraries:  
     ```bash
     pip install pandas seaborn matplotlib numpy scikit-learn pycaret
     ```  

   - The project uses the following main libraries:  
     - `pandas`, `numpy` → data manipulation  
     - `seaborn`, `matplotlib` → visualization  
     - `scikit-learn` → preprocessing, modeling, and evaluation  
     - `pycaret` → automated machine learning (requires Python ≤ 3.10)  

5. **Run the Notebooks**  
   - Open the `.ipynb` files in VS Code (with Jupyter extension installed).  
   - Execute the cells step by step to follow the workflow.  
   - Each notebook is responsible for a different part of the project (e.g., data cleaning, model training).  

---

### 🔹 Running in Google Colab
1. **Open Colab**  
   - Go to [Google Colab](https://colab.research.google.com/).  
   - Upload the `.ipynb` notebook you want to run.  

2. **Upload the Dataset**  
   - Upload `SERVICE_ORDER_BASE.csv` to your Colab environment.  
   - Make sure it is loaded as `df` inside the notebook. Example:  
     ```python
     import pandas as pd
     df = pd.read_csv("SERVICE_ORDER_BASE.csv")
     ```  

3. **Install Missing Libraries**  
   - Run the following inside a Colab cell if some libraries are not available:  
     ```python
     !pip install pandas seaborn matplotlib numpy scikit-learn pycaret
     ```  

4. **Important Note**  
   - ⚠️ If you do not **save a copy of the notebook to your own Google Drive**, any changes you make in Colab will be lost once the session ends.  

---

👉 By following these steps, you can run the full pipeline (from preprocessing to model evaluation) in either environment.  


## 🗃 Release History

*these are just examples below, write your own release notes here (erase these instructions after)*

* 0.5.0 - 08/10/2025  
    * [sprint 5] Release of the first version of the predictive model with documentation.
* 0.4.0 - 26/09/2025  
    * [sprint 4] Predictive model comparison
* 0.3.0 - 12/09/2025  
    * [sprint 3] Data preparation and preliminary predictive model
* 0.2.0 - 29/08/2025  
    * [sprint 2] Exploratory analysis and hypothesis development
* 0.1.0 - 15/08/2025 
    * [sprint 1] Business understanding documentation

## 📋 License

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.dev/Intelihub/Template_M3">UAI</a> by Inteli, <a href="https://www.linkedin.com/in/eduardooliveiralucio?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app/">Eduardo Lucio</a>, <a href="https://www.linkedin.com/in/gabriel-mutter-de-souza-066822377?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app">Gabriel Souza</a>, <a href="https://www.linkedin.com/in/lorenzo-ferrari-aggio?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app">Lorenzo Aggio</a>, <a href="https://www.linkedin.com/in/mariaeduardaoliveiraa/">Maria Eduarda Oliveira</a>, <a href="https://fr.linkedin.com/in/no%C3%A9mie-l%C3%AA-36530a358">Noémie LÊ</a>, <a href="https://www.linkedin.com/in/rebeca-namura-sbroglio-0a85ba358?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=ios_app">Rebeca Sbroglio</a>, <a href="https://www.linkedin.com/in/sara-sbardelotto">Sara Sbardelotto</a>, <a href="https://www.linkedin.com/in/yudi-omaki?trk=contact-info">Yudi Omaki</a> is licensed under <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>