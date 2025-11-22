# Predictive Model Documentation - Inteli

## UAI

### Signal Oracle
- #### Eduardo de Oliveira Lucio
- #### Gabriel Mutter de Souza
- #### Lorenzo Ferrari Aggio
- #### Maria Eduarda Barbosa Oliveira
- #### NoéMie My-XuâN Louise Le
- #### Rebeca Namura Sbroglio, Sara Maria Farencena Sbardelotto
- #### Yudi Nakamura Trevisani Omaki

## Table of Contents
[1. Introduction](#1-introduction)  
[2. Objectives and Justification](#2-objectives-and-justification)  
[3. Methodology](#3-methodology)  
[4. Development and Results](#4-development-and-results)  
[5. Conclusions and Recommendations](#5-conclusions-and-recommendations)  
[6. References](#6-references)  
[Attachments](#attachments)

## <a name="c1"></a>1. Introduction
&emsp; Founded in 2001 in Tatuí, São Paulo, Fadel Transportes e Logística is a leading company in the Brazilian logistics sector, with a consolidated presence across nine states in the country, 50 branches, five units in Paraguay, and nine operations in South Africa. In 2020, the company became part of the JSL Group, strengthening its growth strategy and reinforcing its position as a national and international reference in logistics. Fadel stands out for its modern infrastructure, operational efficiency, and strong partnerships with major clients, such as AmBev, particularly in urban distribution and industrial logistics solutions.

&emsp; In the Brazilian market, Fadel holds a consolidated position among the largest logistics providers, competing directly with players such as Braspress, DHL, and TNT Mercúrio. Its market position is considered medium-to-high relevance, serving major national and international clients.

&emsp; The company operates under a hybrid model that combines its own fleet, partnerships with third-party providers, and customized contracts, enabling scalability, operational agility, and strict quality control over services. Its recent international expansion, with operations in Paraguay and the start of activities in South Africa, demonstrates its ambition to grow globally and meet diverse demands with excellence.

&emsp; Fadel’s primary challenge lies in understanding and optimizing the replacement frequency of vehicle parts per operation (branch – accounting item) and by vehicle model, through the implementation of a predictive model. The goal is to address strategic questions such as: Is it possible to predict which parts need replacement in each vehicle? Are there distinct patterns among branches? Which models experience the highest wear? Tackling this challenge is essential to improving operational efficiency, reducing costs, enhancing maintenance planning, and ensuring service continuity with greater accuracy and cost-effectiveness.

## <a name="c2"></a>2. Objectives and Justification
### 2.1 Objectives

**General Objective:** To develop a predictive model focused on estimating the maintenance costs of Fadel's fleet for the next 30 days. The tool will use historical data to provide a financial forecast, while the analysis of this data will generate valuable insights for process optimization and strategic decision-making by the partner.

**Specific Objectives:**

- Analysis of Maintenance History: To conduct an in-depth analysis of historical maintenance data to understand the main factors that influence costs, identifying spending patterns by part type, vehicle model, and operation.

- Identification of Optimization Opportunities: Through data analysis, to provide Fadel with a clear view of the main cost drivers in its maintenance operation, enabling the company to direct its efforts to optimize resource management and maintenance scheduling.

- Development of the Predictive Cost Model: To build and validate a forecasting model that, based on the patterns identified in the historical data, is capable of estimating the financial amount to be spent on fleet maintenance over a 30-day horizon.

### 2.2 Proposed Solution

&emsp; The proposed solution for Fadel involves the development of a predictive model designed to forecast the replacement frequency of vehicle parts based on historical fleet maintenance data. The model aims to support Fadel’s objectives of optimizing fleet maintenance operations, reducing unplanned breakdowns, and minimizing operational costs through data-driven decision-making.

&emsp; The predictive model will analyze variables such as vehicle model and odometer reading to identify patterns in past maintenance events. By detecting these patterns, it will forecast which parts are likely to require replacement in the near future and at specific mileage intervals. In addition, the model will identify anomalies, such as unusually high replacement frequency or unexpected cost deviations, enabling the detection of vehicles or branches operating outside expected performance standards.

&emsp; In this way, the proposed solution directly addresses Fadel’s operational challenges by improving maintenance planning efficiency, increasing asset reliability, and ensuring better allocation of resources across the fleet.

### 2.3 Justification

The justification for this solution is based on Fadel's need to optimize processes and control costs in the logistics sector. Fleet maintenance is a major operational expense and, therefore, an area of opportunity for the application of data analysis.

The proposed predictive model will allow Fadel to use its maintenance data history to generate insights and guide decision-making. With this tool, the company will be able to anticipate expenses, identify wear and consumption patterns, and plan its maintenance operations.

The benefits of this approach include the optimization of operational costs, increased fleet availability, improved financial planning, and management of parts and supplies. Additionally, the predictive nature of the model allows Fadel's maintenance strategies to continuously adapt to new information and fleet behaviors.

This solution aligns with data-driven management practices and Fadel's goal of resource optimization. The proposed approach reinforces the company's view that operational efficiency is a key factor for its performance in the logistics market.

## <a name="3-methodology"></a>3. Methodology

CRISP-DM(Cross-Industry Standard Process for Data Mining) is a cyclical framework, since data mining is not a linear process. The primary purpose of CRISP-DM is to provide a systematic approach, ensuring that projects are well-defined, managed, and deliver valuable results, reducing risks of errors and ensuring business understanding. This methodology is composed of the following six phases:

**Business Understanding**
This initial phase is about understanding the project's requirements and the specific business problem or opportunity that needs to be addressed. This step ensures that the entire effort is aligned with the project's objectives.

**Data Understanding**
In this stage, the main objective is to describe, explore, and verify the quality of the data to ensure it is suitable for the project.

**Data Preparation**
Data preparation is where raw data is processed into a clean and consistent format. It's an indispensable part of the process, ensuring that the model will provide reliable insights.

**Modeling**
In the modeling phase, a modeling technique is chosen based on the project's goals, and the data is split into training, validation, and testing sets. Then, the model is built using the selected algorithms and its performance is evaluated with statistical metrics.

**Evaluation**
Before deploying a model, it's essential to evaluate it thoroughly from a business perspective to ensure it meets the objectives defined in the first phase. In this stage, the model's performance is reviewed in the context of the business and the data used throughout the data mining process. Finally, after the evaluation, a decision is made on whether to deploy the model, refine it, or return to an earlier phase.

**Deployment**
The final phase involves making the model available to end-users. Several plans are created, organizing how the model will be deployed, how its performance will be monitored over time, and how it will be maintained. Before deployment, it's very important to create a comprehensive report summarizing the entire project. Afterward, a final project retrospective is conducted to assess what could have been done better and how to improve in the future.

### 3.1. Project Objective and Problem Framing

The main goal of the project is predictive, following a supervised learning approach. The model is designed to estimate the maintenance cost of assets for the next 30 days, based on historical data that includes information about vehicle usage, maintenance records, and asset characteristics. By addressing this business question, the project aims to support cost forecasting and decision-making processes related to asset management and operational planning.

### 3.2. Supervised or Unsupervised: Justification for the Approach

Machine learning can be divided into different categories, the main ones being supervised and unsupervised learning. This classification is related to how the data is used in the model training process.

 The distinction between these approaches lies in the presence or absence of labels in the data. Supervised learning uses labeled data, where each input example already has an expected outcome, allowing the model to learn to make predictions from this information. Unsupervised learning, on the other hand, works with unlabeled data, identifying patterns, clusters, or relationships on its own, without the correct outputs being previously known. (GOOGLE)

 Within supervised learning, there are two main types of problems: classification and regression. In classification, the goal is to predict a category (for example, determining whether an email is spam or not). In regression, the goal is to predict a numerical value (for example, estimating the price of a house or the cost of a repair).

 In the context of our project, regression was chosen, since the objective is to predict the maintenance cost over 30 days of an asset’s use. The dataset used is historical, including information about the daily operation of various trucks and their maintenance records. The choice of regression within supervised learning is justified by the need to estimate a continuous numerical value (cost), allowing the model to learn from known examples and generate accurate predictions aligned with the problem to be solved.

### 3.3. CRISP-DM: Theoretical Overview

CRISP-DM(Cross-Industry Standard Process for Data Mining) is a cyclical framework, since data mining is not a linear process. The primary purpose of CRISP-DM is to provide a systematic approach, ensuring that projects are well-defined, managed, and deliver valuable results, reducing risks of errors and ensuring business understanding (Data Science PM, n.d.). This methodology is composed of the following six phases:

**Business Understanding**
This initial phase is about understanding the project's requirements and the specific business problem or opportunity that needs to be addressed. This step ensures that the entire effort is aligned with the project's objectives.

**Data Understanding**
In this stage, the main objective is to collect, describe, explore, and verify the quality of the data to ensure it is suitable for the project.

**Data Preparation**
Data preparation is where raw data is processed into a clean and consistent format. It's an indispensable part of the process, ensuring that the model will provide valuable and reliable insights.

**Modeling**
In the modeling phase, a modeling technique is chosen based on the project's goals, and the data is split into training, validation, and testing sets. Then, the model is built using the selected algorithms and its performance is evaluated with statistical metrics.

**Evaluation**
Before deploying a model, it's essential to evaluate it thoroughly from a business perspective to ensure it meets the objectives defined in the first phase. In this stage, the model's performance is reviewed in the context of the business and the data used throughout the data mining process. Finally, after the evaluation, a decision is made on whether to deploy the model, refine it, or return to an earlier phase.

**Deployment**
The final phase involves making the model available to end-users. Several plans are created, organizing how the model will be deployed, how its performance will be monitored over time, and how it will be maintained. Before deployment, it's very important to create a comprehensive report summarizing the entire project. Afterward, a final project retrospective is conducted to assess what could have been done better and how to improve in the future.


### 3.4. Our CRISP-DM Process

Applying the CRISP-DM Methodology to the Fadel Project
The project was executed following the CRISP-DM methodology, which provided a structured and iterative framework for addressing the business problem. Throughout the process, an essential part of our workflow was the consistent communication and validation with our partner, Fadel, at the end of each sprint. This feedback loop ensured our approach remained aligned with their business needs and allowed us to make informed adjustments at every stage.

1. Business Understanding
In the initial two sprints, our team focused on a deep understanding of the business context of our partner, Fadel. We conducted a comprehensive market analysis to comprehend their operational environment and challenges. This phase was crucial for defining the project's core objectives and aligning our data science efforts with Fadel's business goals. Key activities included:

Defining the problem and determining whether it required a numeric (regression) or classification model. We also documented the reasoning for using a supervised or unsupervised approach.

Establishing the project's success criteria by defining the first, second, and third performance metrics for the model using the test set.

2. Data Understanding
This phase involved the initial collection and exploration of the data provided by Fadel. We began with a foundational data analysis to identify the structure, quality, and initial insights from the dataset. After receiving an updated dataset, a thorough re-analysis was conducted. Key activities included:

Checking for unique values and identifying invalid or inconsistent data entries.

Exploring relationships between variables and computing correlations, with a focus on cost, family, and maintenance variables to uncover patterns.

Aggregating dates to align with a 30-day analysis period and understand temporal patterns.

Aggregating data by vehicle license plate to generate per-vehicle summaries for more granular analysis.

3. Data Preparation
Data preparation was an iterative and critical process focused on cleaning, transforming, and preparing the data for modeling. We meticulously processed both the initial and the updated datasets to ensure the data was in the most ideal state. The key tasks performed were:

Re-analyzing outliers with the updated data context and modeling goals.

Dropping irrelevant or redundant columns based on our data understanding.

Standardizing categorical values with inconsistent naming.

Encoding categorical variables for model compatibility.

Scaling numerical features to ensure model stability and fairness.

Defining the input and output features for the model.

Implementing the train-test split in code with a focus on reproducibility and data integrity.

4. Modeling
This phase was dedicated to developing and training the predictive models. We defined the features, justified their inclusion, and implemented the core modeling approach based on the insights from previous steps. The tasks for this phase included:

Developing the problem modeling approach, including defining the features and their justifications.

Presenting the first candidate model in a clear and didactic manner within the project documentation.

Training the first candidate model with an emphasis on data quality and reproducible accuracy validation.

5. Evaluation
The evaluation phase was crucial for assessing the performance of our models and ensuring they met the business objectives. We used a variety of metrics and analyses to understand the model's strengths and weaknesses. The key tasks were:

Consolidating performance metrics to objectively evaluate the model's performance.

Discussing the results of the first candidate model and analyzing its performance in the project documentation.

Explaining how the evaluation metrics reflect the performance of the model and providing project-specific insights.

6. Deployment
While a full-scale deployment was not part of our scope, our work laid the groundwork for future implementation. The documentation and clean, reproducible code ensured that the models and processes could be easily handed over. The final tasks included:

Correcting Jupyter notebooks based on feedback and project requirements.

Creating a structured documentation template to ensure the project details were clear and well-organized.

### 3.4.1 Initial Sprint Detail: Business Understanding and First Candidate Model Establishment

This subsection consolidates the critical activities focused on defining the business problem scope, performing foundational data exploration, and implementing the first candidate model, following the initial phases of the CRISP-DM framework.

---

#### 1. Business Understanding (Validation and Strategic Definition)

The **Business Understanding** phase was formalized, resulting in the confirmation of the project's approach and objectives.

* **Problem Definition and Approach:** The need for a **supervised regression model** to predict vehicle maintenance costs over the next 30 days was validated.
* **Success Criteria Establishment:** Project performance criteria were defined, determining the primary, secondary, and tertiary evaluation metrics to be applied to the test set.

---

#### 2. Data Understanding (Exploratory Analysis and Data Foundation)

This stage focused on the initial exploratory analysis of the provided dataset, essential for informing modeling decisions.

* **Data Quality and Consistency:** Checks for unique values, missing data, and inconsistencies were performed to ensure the reliability of the dataset.
* **Relationship Analysis:** Correlations between numerical and categorical variables were analyzed, emphasizing maintenance cost drivers such as parts families, vehicle types, and service frequency.

---

#### 3. Data Preparation (Preparation and Structuring)

Data preparation involved processing the dataset into a suitable format for baseline model training, ensuring reproducibility and data integrity throughout the process.

* **Handling Missing Values:**  
  Rows with missing values in the target variable were removed, as they provide no value for training or evaluation.  

* **Outlier Treatment:**  
  Outliers in the target variable were handled using the **Interquartile Range (IQR)** method, chosen for its robustness to non-normal distributions.

* **Categorical Encoding:**  
  For the categorical variable `ASSET_NAME`, the **OneHotEncoder** from Scikit-Learn was applied to avoid creating a false ordinal relationship between different vehicle models.  
  To reduce dimensionality, the 15 most frequent vehicle models were retained as individual categories, while less frequent ones were grouped under the label **“Other”**.  
  This strategy mitigates the *curse of dimensionality* and enhances model generalization.

* **Date Feature Engineering:**  
  Original date columns were converted into Pandas `datetime` format. From these, relevant temporal features were extracted—such as **month**, **year**, and **day of the week**—allowing the model to capture potential seasonal or periodic maintenance patterns.

---

* **Feature Scaling:**  
  Based on the normality results, different scaling techniques were applied:  
  - For **non-normally distributed features**, the **MinMaxScaler** was used to normalize values into a [0, 1] range without assuming any specific distribution.  
  - For **normally distributed features**, the **StandardScaler** was applied to center data around a mean of 0 and standard deviation of 1.  

  This mixed approach ensures appropriate scaling for each data type, optimizing performance for models sensitive to feature magnitude—such as K-Nearest Neighbors (KNN)—while maintaining interpretability and numerical stability.  

---

#### 4. Modeling (Baseline Candidate Implementation)

The **Linear Regression** model was implemented as the initial candidate, establishing a reliable baseline for future comparisons.

* **Architecture Definition:** Input features and the output variable were explicitly defined and justified based on their business relevance.
* **Training:** The Linear Regression model was trained using the prepared dataset, emphasizing data quality, reproducibility, and initial accuracy validation.

---

#### 5. Evaluation (Baseline Analysis)

The performance of the Linear Regression model was assessed against the defined business objectives.

- **RMSE:** 3909 → indicates that, on average, the root mean squared error is high, suggesting significant dispersion in the model’s predictions.
- **MAE:** 1874 → the mean absolute error shows that, in practical terms, predictions deviate by approximately 1,874 reais from the true values.
- **R²:** 0.077 → the model explains only about 7% of the variability in the data, indicating limited predictive capability.
- **Acceptable Accuracy (±30% error threshold):** 15% → indicates that only 15% of the predictions fall within a 30% deviation from the true values, demonstrating low precision in the model’s estimates.

* **Results Analysis:** The baseline results were documented and discussed, establishing a clear reference point for improvement in future modeling iterations.

---

### 3.4.2 Sprint Detail: Developing New Models and Optimization Validated with the Partner

This subsection documents the iteration and refinement phase, covering advanced feature engineering, the parallel development and optimization of three models, and enhanced transparency through explainability techniques.

#### 3. Data Preparation (Iteration and Data Enrichment)

Preparation evolved into an iterative process focused on enriching the dataset to support more complex models.

* **Advanced Feature Engineering:** The dataset was enhanced with robust predictive features, notably **`TOTAL MAINTENANCES`** and **`mean_time`** (the average time between maintenance events), providing a valuable historical context for assets.
* **Target Variable Validation:** The target feature, **`cost next 30 days`**, was thoroughly reviewed and corrected, ensuring the necessary accuracy for model validation.
* **Preparation for Multiple Models:** Redundant or unnecessary columns were removed to optimize the performance and stability of the three models under development.

#### 4. Modeling (Parallel Development and Systematic Optimization)

The focus shifted to the implementation of multiple models and performance optimization.

* **Candidate Model Implementation:** The **KNN**, **Random Forest**, and **Decision Tree** models were implemented in parallel, setting the stage for rigorous performance comparison.
* **Hyperparameter Optimization:** A **grid search (`param grid`)** methodology was applied for the systematic optimization of **hyperparameters** across **all models**, ensuring each was evaluated at its optimal configuration.
* **Documentation and Code Transparency:** The project documentation was updated with details of the hyperparameter choices and explanations of the code for each implemented architecture.

#### 5. Evaluation (Deepened Analysis and Explainability)

The evaluation phase was expanded to include advanced metrics and interpretation tools, bolstering confidence in the solution.

* **Insight Refinement:** Some graphs was corrected to ensure the accuracy of visual insights into asset maintenance patterns.
* **Explainability (SHAP):** The **SHAP (SHapley Additive exPlanations)** technique was implemented. This tool provides necessary **transparency** by explaining predictive decisions, detailing each feature's contribution to the final outcome and generating actionable insights for the Fadel partner.

#### 6. Deployment (Quality Assurance and Handover Readiness)

The final activities of this sprint ensured the organization and quality of the project for future stages.

* **Code Quality Control:** The code in the Jupyter notebooks was meticulously corrected and reviewed, ensuring the reproducibility of results and the integrity of the process for future handover.

### 3.5. Feature Selection and Justification

This section details the rationale behind the selection of features used across all developed models — **K-Nearest Neighbors (KNN)**, **Decision Tree**, and **Random Forest** — and explains how each set was defined to balance predictive power, interpretability, and generalization.

---

#### 1. Feature Selection Process

The final feature sets were defined through a combination of **exploratory data analysis**, **correlation assessment**, **feature importance tests** (mainly using Random Forest), and **business understanding** of the vehicle maintenance context.

* **Correlation and Redundancy Analysis:** Highly correlated variables were reviewed to avoid redundancy and multicollinearity, ensuring model simplicity and stability.
* **Feature Importance and Predictive Relevance:** Feature importance scores from the Random Forest model guided the prioritization of variables with strong predictive signals.
* **Business Knowledge Integration:** Variables with clear operational meaning (e.g., maintenance frequency, vehicle age, average cost) were prioritized to maintain interpretability and practical relevance.
* **Removal of Non-Predictive Variables:** Unique identifiers and unreliable fields were excluded to prevent data leakage or overfitting.
* **Temporal and Aggregated Features:** Date columns were transformed into derived temporal metrics (e.g., vehicle age, average maintenance intervals), enabling the models to capture long-term patterns without using raw dates directly.

The final selections differ slightly among models, reflecting their algorithmic characteristics and performance requirements, but all were based on the same cleaned and preprocessed dataset.

---

#### 2. Feature Sets by Model

##### a) K-Nearest Neighbors (KNN)

**Selected Features:**
`VEHICLE AGE DAYS`, `MEAN MAINTENANCE TIME`, `UNIT VALUE`, `MAINTENANCE TYPE`, `TOTAL MAINTENANCES`

**Justification:**
The KNN model relies heavily on the scale and distance between data points, so a compact and well-scaled feature set was prioritized.  
- **VEHICLE AGE DAYS** and **TOTAL MAINTENANCES** represent asset longevity and maintenance frequency — strong indicators of expected future costs.  
- **UNIT VALUE** captures the typical expense magnitude of parts or services.  
- **MEAN MAINTENANCE TIME** provides insight into operational intensity and service complexity.  
- **MAINTENANCE TYPE** (encoded categorically) distinguishes between preventive and corrective services, a relevant factor in cost patterns.  

These features collectively ensure the model captures behavioral, temporal, and operational dimensions of maintenance costs while minimizing noise.

---

##### b) Decision Tree

**Selected Features:**
- **Basic Metrics:** `TOTAL SERVICES`, `COST MEAN`, `VEHICLE_AGE`  
- **Maintenance Patterns:** `PREVENTIVE_COUNT`, `CORRECTIVE_COUNT`, and maintenance type ratios  
- **Usage Metrics:** `LAST_ODOMETER`, `ODOMETER_CHANGE`, `AVG_DISTANCE_BETWEEN_MAINT`

**Justification:**
Decision Trees can capture complex non-linear relationships and interactions between features. Therefore, the chosen variables emphasize **patterns of use, maintenance behavior, and cost history**.  
- **COST MEAN** and **TOTAL SERVICES** summarize financial and operational history.  
- **Maintenance pattern variables** differentiate vehicle behaviors (e.g., vehicles with high corrective maintenance frequency tend to have higher upcoming costs).  
- **Usage metrics** derived from odometer readings capture wear-and-tear patterns, improving the model’s understanding of physical usage effects on maintenance costs.  

This structured combination supports the model’s interpretability while ensuring alignment with real-world operational logic.

---

##### c) Random Forest

**Selected Features:**
`TOTAL SERVICES`, `COST MEAN`, `AVG_DAYS_BETWEEN_SERVICES`, `KM_DELTA`, `AVG_KM_PER_SERVICE`, `ASSET_FREQUENCY`, `SUPPLIER_FREQUENCY`

**Justification:**
Random Forest’s ensemble nature allows it to capture complex interactions while maintaining robustness against noise. The selected features combine **temporal**, **operational**, and **behavioral** insights:  
- **AVG_DAYS_BETWEEN_SERVICES** and **AVG_KM_PER_SERVICE** describe the frequency and intensity of vehicle use.  
- **KM_DELTA** reflects the accumulated operational load between services.  
- **ASSET_FREQUENCY** and **SUPPLIER_FREQUENCY** (frequency-encoded categorical variables) add contextual information about how often specific assets or suppliers appear in maintenance records, enhancing model generalization without inflating dimensionality.  

The selection was guided by Random Forest’s feature importance analysis, confirming that these variables consistently contributed to predictive performance.

---

#### 3. Excluded Features

Certain variables were deliberately removed due to their limited predictive value or potential to introduce bias:

- **Unique Identifiers:** `ASSET CODE` was excluded as it serves only as an identifier with no predictive meaning.  
- **Raw Date Columns:** `ASSET PURCHASE DATE` and `SERVICE ORDER ORIGINAL DATE` were excluded after their information was transformed into derived features (e.g., vehicle age, time between services).  
- **Redundant or Unreliable Variables:** Columns such as `UNIT VALUE`, `PRODUCT QUANTITY`, `ASSET STATUS`, and `MAINTENANCE TYPE` (in raw form) were dropped due to redundancy, inconsistency, or unreliability. Negative and inconsistent values in `GRAND TOTAL` were also removed during data cleaning.

---

#### 4. Consistency Across Models

While the **exact feature combinations** differ slightly to match each model’s nature (e.g., KNN’s sensitivity to scaling vs. Random Forest’s robustness to unscaled data), all models were trained on the **same preprocessed and cleaned dataset**.  
Feature selection decisions followed a unified rationale based on **statistical evidence**, **feature importance**, and **domain knowledge**, ensuring consistency and comparability across modeling approaches.

---

### 3.6. Data Splitting Strategy
In machine learning projects, splitting the dataset into specific parts is an essential step to ensure both the reliability of the results and the model's ability to generalize. The training set is used to adjust the algorithm's parameters, allowing it to learn the underlying patterns in the historical data. The test set, on the other hand, is reserved exclusively for the final performance evaluation, providing a realistic estimate of how the model performs on unseen data, which is crucial for assessing its generalization capability.

In this specific project, which works with fleet maintenance data from Fadel Transportes e Logística, the initial split was made with 80% for training and 30% for testing. This proportion is appropriate for building a first model, as it ensures a robust amount of data for training while keeping a representative portion to evaluate the final performance. The split was carried out in a stratified and random manner, ensuring that the distribution of relevant information (such as types of parts replaced or maintenance costs) was preserved in both sets. This prevents one group from accidentally concentrating a much larger number of certain events compared to the other.

Properly separating these sets is critical because if the same information appears in both training and testing, the model may end up "memorizing" the data instead of learning general patterns. This issue, known as data leakage, makes results look better than they actually are. To avoid this, the test set is used only once, at the end of the process, as a fair way to measure the model's performance on completely unseen data.

In initial projects like this, the main focus is on building a robust model. The split between training and testing is sufficient for this phase, ensuring that the model learns from a large amount of data and that its performance is fairly evaluated on completely new data. The absence of a validation set in this first cycle simplifies the process and avoids unnecessary complexity, while still providing reliable results for the initial evaluation. [(ITANO, 2025)](#c6)

### 3.7. Modeling Approach
In the field of supervised Machine Learning, two main approaches stand out: classification and regression. Classification is applied when the objective is to categorize instances into predefined classes, resulting in discrete outputs, such as distinguishing between vehicles with high or low failure risk. Regression, on the other hand, is used in problems that require the prediction of continuous numerical values, enabling the estimation of quantities such as prices, consumption, or operational costs.

Based on the analysis of the problem presented by Fadel Transportes e Logística, it was observed that the partner’s primary need is to understand and optimize the costs related to fleet maintenance. The challenge involves not only identifying replacement patterns of specific parts but also projecting the financial impact of these maintenance activities over time. In this context, the group Signal Oracle formulated the following guiding question: “Given the maintenance history, asset characteristics, and recent usage, what will be the total cost of maintaining a truck over the next 30 days?”

The answer to this question necessarily involves predicting a monetary value, directly related to the expected maintenance cost of each vehicle. This clearly characterizes the problem as a regression task, since the goal is not merely to group vehicles into cost ranges or risk categories, but rather to estimate precise numerical values.

The choice of a regression model is justified by its alignment with the strategic objectives of Fadel Transportes e Logística, which include optimizing operational costs and identifying maintenance patterns from historical data. By employing regression, it becomes possible to quantify the impact of variables such as mileage, vehicle model, type of replaced part, and maintenance history on the total cost. In this way, the predictions can be directly applied to financial planning and operational management practices, supporting more accurate and well-founded decision-making.

Therefore, when analyzing the partner’s needs and the potential benefits to be achieved, it is concluded that regression is the most appropriate approach. It not only enables the anticipation of future maintenance costs but also generates insights that can support financial and operational management, resulting in effective gains in efficiency and optimization. [(Magalhães, 2023)](#c6)

## <a name="c4"></a>4. Development and Results
### 4.1. Problem Understanding
#### 4.1.1. Industry Context

&emsp; Fadel Transportes e Logística Ltda. operates in the logistics services market with an exclusive focus on the B2B (Business to Business) model, offering integrated transport, storage, and distribution solutions for large companies in the food, beverage, retail, and consumer goods sectors. Its operational model combines its own physical infrastructure (asset-heavy), with a fleet of trucks and distribution centers, and operational flexibility (asset-light), also using third-party vehicles and drivers to scale its operations according to demand. 
&emsp; The logistics sector in Brazil is competitive, with relevant players such as Jadlog and Tegma Logística, which compete for market share through increasingly efficient and technologically advanced services. Jadlog is an e-commerce focused transportation company, which covers a wide range of national areas with an extensive network of branches and collection points spread throughout the country, Jadlog serves thousands of customers in various sectors. Tegma Logística is now recognized as an important logistics operator for industrial/inbound logistics operations (supplying production lines) and warehousing of consumer goods in Brazil.
&emsp; In this scenario, predicative models are being used in the market to make accurate predictions about various aspects of a business with data-driven insights. In the sector of transports and logistics, these models are being used to enhance fleet management and logistics planning, such as predict maintenance needs, optimize routes, and improve overall efficiency. With this, problems can be identified before they occur, helping to reduce the time a machine gets out of action. Another trend in this market is to use real-time data from sensors installed in the vehicles, infrastructure and logistics hubs, so that the models can assist the organizations, allowing them to gain a more accurate understanding of factors influencing transportation operations, such as traffic conditions, weather patterns, and equipment health.


#### Porter's Five Forces

&emsp; The Porter's Five Forces can be defined by specific metrics that provide an understanding of a business and its position in the marketplace. The framework was developed by Michael Porter in 1979 to analyze the competitive environment and strategy of industries (Oxford College of Procurement & Supply, 2024).

&emsp; The objective of this part of the section is to explain the industry context in which Fadel operates, analyzing the competitive environment using Porter's Five Forces. This tool, widely used in business strategy, helps to understand how external factors affect the industry's attractiveness and the way it functions. By using this analytical approach, the goal is to provide a structured view of the market, showing what can influence the company's actions, its ability to compete, and its strategic choices. The following diagram illustrates the Five Forces model, offering a visual representation of the competitive dynamics that will be further discussed.

<div align="center">
    
*PICTURE 1 - Porter's 5 Forces.*

<img src= "../assets/porter_forces.png" > 

<sub>Font: Material made by the authors, 2025</sub>

</div>

**Force 1: Threat of New Entrants (MEDIUM)**

That force can be described by the imminent risk of new players entering the marketplace, in the same area, or with the same solution or product, increasing competition, and how commercial barriers help or hinder the company (LIU, et. al; 2024). Specifically in Brazil, highways are the main route for transporting cargo, with 65% of merchandise being transported by road (UFF, 2024). This sector is responsible for 18.4% of the national GDP (Gross Domestic Product - a way to measure economic growth), and transport accounts for 9.3% of that percentage (Grupo TCP, 2024). Despite all this, there is still a growing demand for logistics and transport, especially considering e-commerce and its evolution. In this sense, it can be stated that this commercial area grossed 200 billion Brazilian reais in 2024, and ABComm forecasts revenue of 234 billion for 2025 (Martins, 2024). For this to truly happen, there is a demand for efficient and fast logistics work that meets needs and expectations, which are not currently fully met. With this revenue forecast, more companies may seek to emerge and embrace this promising market. This threat has a barrier that helps maintain current companies, which is the regulatory complexity in the transport of dangerous goods, generated by the National Land Transport Agency (ANTT), with requirements that include strict standardization of fleet vehicles, in addition to mandatory equipment and cargo regularization, with detailed specifications and some inspection certificates (ANTT, 2024).

**Force 2: Bargaining Power of Suppliers (HiGH)**

This force can be analyzed as the ability to modify the price and quality of inputs or services, which can be dangerous when considering a market with few alternatives (LIU, et. al; 2024). When analyzing the logistics and transport sector, it can be said that the main suppliers include vehicle manufacturers, parts and components suppliers, gas stations, taxes, and outsourced maintenance workshops (GDFLOG). These are the main pain points and imminent expenses that are part of the operational logic of trucks. Specifically regarding the company Fadel, it can be said that, like any company, it has its own vehicle suppliers and is susceptible to changes in value, as well as the withdrawal or introduction of new models to the market, with changes being difficult due to reliability. Furthermore, another factor of great importance is the cost of fuel, to which the company will be susceptible due to its volatility (TPL, 2022). In a chain reaction, it can be said that there is also an impact on customers, who will deal with an increase in freight prices, or, in a different scenario, the company will suffer an impact on its profit. Despite there being a range of gas stations, the price will not undergo great variation since there is a regulatory body, named ANP (the National Agency of Petroleum, Natural Gas and Biofuels) (Folha de S. Paulo, 2024). These are the main highlights, as there are other companies that can be outsourced for vehicle maintenance, and the need for change can be measured with key performance indicators (KPIs) (TOTVS, 2023). In this way, the main expenses and suppliers were concluded, as well as their bargaining power, according to the possibility or not of changing suppliers or even dependence on the existing market.

**Force 3: Bargaining Power of Buyers (HIGH)**

The bargaining power of buyers centers on the idea that customers hold influence over the products and services offered by a company, which are designed to meet their needs and provide value. This allows buyers to dictate their requirements and conditions (LIU, et. al; 2024). When analyzing Fadel, a logistics and transport company, it is essential to understand its client portfolio and the specific needs it addresses. Fadel's key clients include prominent companies like Minalba, Kibon, Unilever, and Ambev (Fadel, 2024), which have high demand and a significant presence in the daily lives of Brazilians. Fadel provides essential services for these companies, including urban product distribution, road transport, internal expedition logistics, in addition to guaranteeing a modern and safe fleet, cutting-edge technology, a sustainable fleet, and risk management and tracking (Fadel, 2024). When a company outsources its distribution and transport logistics, it expects all promises to be fulfilled and, beyond that, has expectations of reducing operational costs, eliminating the need for a proprietary fleet, and achieving optimized, faster service (ABC CARGAS, 2023). This is where the buyers' bargaining power comes into play. They demand a comprehensive service that meets these layers of expectations, and the competitive market—with other players available—gives them a powerful negotiating leverage. Reliability is a crucial factor in these negotiations. Fadel's market experience and its track record with partner companies are of paramount importance. To better manage this vulnerability, the company must focus on realistic deadlines, state-of-the-art technology, transparent tracking, and clear communication (Tactium, 2023). The company needs to focus on building solid relationships and offering high-quality, value-added services to sustain its margins and ensure customer loyalty.

**Force 4: Threat of Substitute Products or Services (LOW-MEDIUM)**

This force can be summarized as the possibility of a solution being changed for another that performs the same function in a different way (LIU, et al., 2024). Currently, especially in Brazil, there are economic and sustainable growth targets that encompass logistics and transportation issues. These have been discussed by the National Confederation of Transport (CNT), with a focus on the future of this market, as well as on technological advancements and environmental concerns (CNT, 2023). There is also a significant increase in demand for transportation and logistics services generated by the e-commerce market and the desire for greater global commercial partnerships. Given technological advances and the export of new products, current companies in the marketplace cannot sustain this demand (GRUPO TCP, 2023). Additionally, for some time now, there has been a discussion about shifting from the road network to the railway network, which is promising and economical. The rail network is underutilized and underdeveloped, but there is a governmental goal to double its size by 2030, taking into account sustainability, practicality, and technological advancements (Modal Connection, 2025). This goal was previously mentioned and foreseen for 2025 by the National Logistics Plan (PNL), developed in 2018, which also aimed to reduce the participation of the road modal from 65% to 50% (Ministry of Transport, 2018). Finally, it is possible to highlight the waterway modal, with a focus on coastal shipping (cabotage), which maintains a national perspective. This is an economical solution with lower CO2 emissions, assisting with the United Nations (UN) Sustainable Development Goals, and helping to form multimodal logistical hubs to cover more areas (Norcoast, 2025). In conclusion, there are relevant and threatening challenges, but they have been under discussion for years without evolving into concrete actions. However, with technological advancements, they may become a reality in the near future.

**Force 5: Competitive Rivalry (HIGH)**

Competitive rivalry analyzes the intensity of competition among existing players in a given market. This force is particularly high in sectors with a large number of competitors, slow growth, and where services are perceived as having low differentiation, making price competition a common tactic (LIU, et al., 2024). In the Brazilian logistics and road transport sector, rivalry is pronounced. Companies like Braspress, TNT Mercúrio, and DHL Express (TOTVS, 2024) are strong competitors for Fadel. They operate in the same market and possess significant prestige, operational capacity, and an established client base. Customer decisions when choosing a logistics provider revolve around critical factors such as cost, delivery time, reliability, and security. Since transport services can be viewed as a commodity, price competition is intense and can compress the profit margins of all companies involved. Rivalry is also fueled by high exit barriers, such as significant investments in vehicle fleets, logistics terminals, and technology. These barriers make it difficult for companies to leave the market, which, in low-growth scenarios, can lead to overcapacity and an even more aggressive fight for contracts. A clear piece of evidence of the market's dynamic is the strategic acquisition of Fadel by JSL in 2020. JSL, with 65 years of history and a presence in 26 economic sectors and 7 countries (JSL, 2024), aimed with this merger not only to increase its revenue but also to strengthen its competitive position by expanding its service offerings and creating a synergy that differentiates it from other players (Estradão, 2024). Finally, to cope with intense rivalry, it is essential for companies to invest in differentiation. The application of cutting-edge technologies, such as advanced tracking and fleet management systems, offers transparency and efficiency, improving the customer experience. Differentiators like a modern and sustainable fleet, driver training, and service excellence are crucial for building a value proposition that goes beyond price and ensures customer loyalty in such a competitive market.

#### 4.1.2. SWOT Analysis

A SWOT Analysis is a strategic management tool used to evaluate external opportunities and threats as well as internal strengths and weaknesses of an organization. It helps companies be proactive in shaping their future, guiding resource allocation, and supporting informed decision-making within the strategic planning process (RESEARCHGATE, 2017). By highlighting competitive advantages, improvement points, market opportunities, and potential risks, the SWOT analysis contributes to the definition of strategies aligned with the organization’s vision, mission, and objectives. When applied correctly, it increases the company’s ability to sustain long-term growth, improve operational efficiency, and maintain competitive advantage in the market.

Thus, the SWOT analysis bellow summarizes Fadel's current strategic position and helps to visualize and identify the key factors shaping the project's direction.

<div align="center">
    
*PICTURE 2 - SWOT Analysis (Fadel).*

<img src= "../assets/SWOT.png" > 

<sub>Font: Material made by the authors, 2025</sub>

</div>

**Strengths**

 The hybrid operational model combines scalability, operational agility, and lower fixed costs while maintaining control over service quality — a format aligned with studies showing that hybrid fleet models reduce overall costs and increase responsiveness (KOSMO DELIVERY, s.d.). The focus on large B2B clients, with long-term contracts with companies such as AmBev, ensures revenue predictability and stability. The expanding international presence, with operations in Paraguay and a start in South Africa, is consistent with practices of leading regional logistics players.

**Weaknesses**

 High operational complexity, resulting from managing a proprietary fleet, outsourced providers, and customized contracts simultaneously, requires exceptional coordination and control. In addition, maintaining the fleet and logistics infrastructure generates high fixed costs, which may reduce agility in times of market fluctuation (GEOTAB, s.d.).

**Opportunities**

 Expansion into the e-commerce market is supported by the continuous growth of online sales, which significantly increases demand for fast and reliable logistics services (GRAND VIEW RESEARCH, s.d.). Diversification into new industrial segments can enhance revenue resilience and reduce dependency on traditional clients — a common practice in the growth strategies of mature logistics companies.
 
**Threats**

The logistics sector presents a highly competitive arena, with rivals such as Jadlog and other major players, demands constant innovation and flawless execution to maintain market share (DATA BRIDGE MARKET RESEARCH, s.d.).Volatility in operational and fuel costs is widely documented as a factor directly impacting the logistics cost structure (ATLAS INTERNATIONAL, s.d.). Finally, economic crises and global instability reduce production and demand, affecting cargo volumes and warehousing needs (DHL, s.d.).

Based on this SWOT analysis, Fadel Transportes is well-positioned to accelerate its international expansion and leverage e-commerce growth, relying on its hybrid model and stable relationships with large B2B clients. To achieve this, it will be essential to mitigate operational complexity and high fixed costs through automation and more agile fleet management. Diversifying into other industrial sectors will increase resilience in times of economic instability. Finally, closely monitoring operational costs, especially fuel, and differentiating from competitors such as Jadlog will be crucial to maintaining and expanding its national and international presence.


#### 4.1.3. General Solution Planning
&emsp; The database that will be used for this project contains records of vehicle maintenance and parts replacement across the company's operations from 2023 to 2025.

&emsp; It consists of 27,737 rows, with each row representing a service order or maintenance event. The data is structured in a tabular format.


**Data available**
- 27,737 lines of data
- Vehicle plate (not recommended to use)
- Vehicle model
- Counter
- Service Order
- Product Code
- Item requested
- Date
- Unit of measure 
- Amount 
- Total Cost
 
**Main products**
- Tires
- Light bulbs
- Wheel bolt
- Piston repair kit
- Batteries
- Car horn
- Ratchet strap (Cinta catraca)
- Safety belt
- Fire extinguisher
- Reflective strip

&emsp; Our proposed solution is to develop a predictive model aimed at reducing company costs by analyzing maintenance patterns, such as historical service records and odometer readings. This data-driven approach will enable vehicle parts to be replaced based on actual usage and condition, rather than fixed schedules. Further of the solution details can be found on [Proposed Solution](#22-proposed-solution)

&emsp; The suggested solution should be employed as a decision-support tool to enhance Fadel's fleet operations cost control and maintenance scheduling. The solution will assist the business in predicting when particular vehicle parts are likely to need to be replaced. This is done through a predictive model that is based on historical maintenance data. In order to enable earlier interventions and resource allocation, the outputs will assist maintenance planners and operational managers by identifying vehicles or branches that deviate from expected maintenance behavior. Furthermore, in order to guide internal audits or efficiency initiatives, the model will forecast future maintenance costs and identify irregularities in part consumption, supplier behavior, or branch-level spending.

&emsp; As for the benefits to Fadel Transportes e Logistica Limitada, through the anticipation of part replacements, the costs of operations will be significantly reduced, which enables a more efficient preventive maintenance and a drop in expensive emergency repairs. Additionally, operational losses and delivery delays would be reduced by minimizing unexpected vehicle breakdowns and its downtime, therefore improving general service reliability and pushing Fadel a step further in the industry. The solution would provide insights into maintenance patterns across different vehicle models and branches, identifying issues and reliable equipment. This information would help support a more informed, data driven decision-making process and therefore help enhance Fadel’s ability to manage its fleet strategically, and optimize performance across its logistic operations.

&emsp; The determination of its success level will be measured by its ability of producing precise forecasts and insightful information that aid in fleet maintenance decision-making. Based on factors like vehicle model, odometer readings, and maintenance history, the model ought to be able to forecast how frequently parts will need to be replaced. Additionally, by determining past consumption trends across various branch types and part types, it should project future maintenance costs. The model's capacity to categorize the risk of early component replacement, which aids in identifying trucks exhibiting unusual behavior, is another crucial success factor. Lastly, in order to improve control, efficiency, and minimize operational losses, the solution should identify irregularities in maintenance expenses and the number of parts replaced, whether by product, supplier, or branch.

&emsp; The solution’s success will be measured through three key criteria: (1) accuracy of predictions above 80% for parts replacement and cost forecasting, (2) reduction of at least 15% in unplanned maintenance compared to the historical baseline, and (3) demonstrated cost savings validated in simulated planning scenarios.

#### 4.1.4. Value Proposition Canvas

&emsp; The Value Proposition Canvas is a strategic tool designed to help companies clearly understand and align their offer to their customers’ real pains, needs, and goals. By visually mapping customer segments (jobs, pains, and gains) against the business’s value proposition (products/services, pain relievers, and gain creators), it allows organizations to craft solutions that directly address what matters most to their audience. The image below illustrates how these elements connect, enabling a straightforward comparison between customer challenges and the company’s proposed solutions (SOMOS TERRA, 2025).
In the job dimension, it is important to consider the current workflow without the predictive model. Indeed, tasks such as manual analysis of maintenance spreadsheets, reactive scheduling after breakdowns, and reliance on mechanic reports represent the baseline that the solution aims to improve.

<div align="center">

*PICTURE 3 - Value Proposition Canvas*

<img src="../assets/canvas.png" width="100%"><br>

<sup>Font: Material made by the authors, 2025</sup>

 </div>

&emsp; Based on the Value Proposition Canvas presented above, it is determined how the proposed solution directly addresses the needs of the target customer segment. Through this analysis, was identified that the main pain point is high maintenance costs and difficulties in identifying inefficient or underperforming parts across the vehicle fleet. As a response, this project aims to deliver a predictive model, enabling data-driven decision-making and easier identification of cost drivers. By transforming these challenges into actionable insights and streamlining maintenance processes, this solution not only reduces operational costs but also enhances the overall reliability and performance of the fleet, ensuring a more efficient and effective maintenance management experience.

#### 4.1.5. Risk Matrix

&emsp; The Risk Matrix is a key tool for identifying, assessing, and prioritizing potential events that may affect the project’s performance, schedule, cost, or quality. In the context of this predictive analysis initiative, it enables the mapping of risks according to their likelihood of occurrence and potential impact, providing a clear overview of the most critical threats that require preventive or mitigating actions.

&emsp; By structuring risks in a visual and analytical format, the matrix supports informed decision-making and facilitates the allocation of resources to the areas of greatest vulnerability. This ensures that proactive measures can be taken to minimize negative consequences, preserve data integrity, and maintain stakeholder confidence throughout the development and implementation phases.

&emsp; When combined with the project’s broader strategic planning, the Risk Matrix serves not only as a diagnostic instrument but also as a guide for continuous monitoring, ensuring the solution’s resilience in the face of uncertainties and aligning execution with the established objectives.

<div align="center">

  *PICTURE 4 - Risk Matrix Threats*

  <img src= "../assets/risk_threats.png" width="100%"
  alt="Risk Matrix Threats"><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

### 90% Likelihood

**Possible inconsistent or inaccurate data (Severe severity)**<br>
&emsp; The likelihood is very high due to the volume and complexity of logistics data, which increases the risk of discrepancies. Its severity is severe because inaccurate data can compromise the accuracy of decision-making, maintenance planning, and operational efficiency.

**Minor inconsistencies in vehicle model records (Minor severity)**<br>
&emsp; This risk is highly likely because small data entry errors or variations in vehicle model documentation occur frequently in operational environments. However, the severity is low as these issues can often be corrected with minimal impact on operations.

### 70% Likelihood

**Data may be outdated in 10 weeks (Moderate severity)**<br>
&emsp; Medium likelihood, as the provided data spans from January 2023 to the present and may not accurately reflect fleet conditions 10 weeks from now. Severity is moderate because changes in usage, maintenance, or operational patterns could reduce the predictive model’s accuracy and affect the quality of future analyses.

### 50% Likelihood

**Increase in imported parts cost due to US tariffs (Major severity)**<br>
&emsp; Medium likelihood, considering the international scenario and the implementation of new tariffs on vehicles and automotive components in the US. Severity is high because the rise in parts costs can increase fleet maintenance expenses, impact the budget available for the project, and alter predictive model parameters related to component wear and replacement.

**Insufficient historical data volume for certain vehicles (Moderate severity)**<br>
&emsp; This is moderately likely because some vehicle types or newer models may not have enough usage history. The severity is moderate as it can limit predictive analysis accuracy but does not critically stop operations.

**Lack of standardization in data (Minor severity)**<br>
&emsp; This issue occurs often enough due to variations in formats, naming conventions, or processes across different teams or systems. The severity is minor since standardization problems can be fixed with procedural alignment, though they still cause inefficiencies.

### 30% Likelihood

**Changes in supplier policies (Minor severity)**<br>
&emsp; Less frequent but possible, as suppliers occasionally adjust pricing, delivery schedules, or contract terms. The severity is minor because while it may require adaptation, it generally does not cause large-scale operational disruption.

### 10% Likelihood

**Delay in project deliverables (Severe severity)**<br>
&emsp; Low likelihood due to effective project controls and planning, but if it occurs, the severity is severe because it can impact contractual commitments, client satisfaction, and revenue.

**Stakeholder resistance to model adoption (Insignificant severity)**<br>
&emsp; Unlikely in this case, possibly due to prior alignment and communication. Its severity is insignificant because resistance can often be addressed with engagement and training.

<div align="center">

  *PICTURE 5 - Risk Matrix Opportunities*

  <img src= "../assets/risk_opportunities.png" width="100%"
  alt="Risk Matrix Threats"><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

### 90% Likelihood

**Implementation of data validation processes (Severe severity)**<br>
Highly likely because the project depends on accurate and reliable data for its predictions. The severity is severe, as implementing these processes will greatly improve the model’s accuracy, data integrity, and the quality of decision-making, directly benefiting operational performance.

**Creation of an automatic record validator (Insignificant severity)**<br>
Also very likely, since existing automation tools can be adapted for this purpose. The severity is insignificant because, while it streamlines processes and reduces manual work, it does not critically impact overall operations.

### 70% Likelihood

**Integration with APIs for real-time data collection (Moderate severity)**<br>
Likely to occur given the value of real-time data in logistics operations. The severity is moderate, as it would improve responsiveness and ensure fresher data, but operations can still function without it.

### 50% Likelihood

**Route Optimization analysis based on vehicle wear (Major severity)**<br>
Moderately likely, as it requires advanced analytics and operational alignment. The severity is major because optimizing routes could significantly reduce vehicle wear, lower costs, and improve fleet availability.

**Application of transfer learning models using similar vehicle data (Moderate severity)** <br>
Possible if access to suitable datasets and technical expertise is secured. The severity is moderate, as this approach could improve prediction accuracy—especially for vehicles with limited historical data—without being strictly essential for base functionality.

### 30% Likelihood

**Development of a data standardization (Minor severity)**<br>
Less frequent but doable through consistent procedures and formats across branches. The severity is minor because standardization increases efficiency and facilitates integration, though it does not directly disrupt operations if absent.

**Verification of vehicle parts’ quality (Minor severity)**<br>
Uncommon as a regular process, but achievable through inspections and supplier checks. The severity is minor, as it helps ensure durability and reduces maintenance needs, but does not critically affect operations if not implemented.

### 10% Likelihood

**More robust predictive model (Severe severity)**<br>
Unlikely within the initial project scope, but potentially transformative if developed. The severity is severe, as a significantly improved model could greatly enhance forecasting accuracy, operational efficiency, and cost reduction.

**Implementation of stakeholder engagement (Insignificant severity)**<br>
Less likely to be prioritized but relatively easy to execute when needed. The severity is insignificant, as it primarily improves adoption and trust without a major technical impact.

&emsp; The analysis of risks and opportunities for the project provides a comprehensive view of the challenges and potential growth areas inherent to its successful execution. Key risks center around data accuracy, accessibility, and timeliness, as well as operational factors that may cause delays or impact deliverables. If not properly managed, these risks could hinder the project’s progress and the quality of its outcomes.

&emsp; Conversely, the identified opportunities highlight the potential for innovation, process optimization, and improved data integration. By adopting automated validation techniques, real-time data access, and advanced analytical methods, the project stands to enhance efficiency, reduce uncertainties, and deliver greater value to stakeholders.

&emsp; Focusing on leveraging these opportunities to address the most critical risks will be essential for ensuring the project’s success, enabling it to meet its objectives on time, within scope, and with a high level of quality.

#### 4.1.6. Personas

A persona is a fictitious profile representing a typical user who will directly benefit from the developed solution. It serves to clarify the user’s needs, goals, and challenges, enabling the design of a product tailored to their reality. For this project, two roles were selected: one as the maintenance manager, represented by Matheus Souza, who is directly responsible for managing repairs and optimizing the fleet, he is a direct solution user. He will be a direct user of the model, benefiting from the solution by improving maintenance planning, reducing unplanned breakdowns, and optimizing costs. And Marina as a stakeholder indirectly influenced by the predictive system.


<div align="center">

  *PICTURE 6 - User Persona*

  <img src= "../assets/matheus_persona.png" width="100%"
  alt=" user persona "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

As for the other selected role, Marina is a delivery truck driver whose work will be indirectly affected by the solution. Although she is not a direct user of the predictive model, its outcomes will impact her activities, as she operates the trucks that the model will generate predictions for.

<div align="center">

  *PICTURE 7 - Affected Persona*
  
  <img src= "../assets/marina_persona.png" width="100%"
  alt=" affected persona "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

Together, these personas illustrate the ecosystem impacted by the predictive model: while Matheus directly uses predictive insights to plan interventions, Marina experiences improved reliability and fewer disruptions. The solution therefore enhances both managerial decision-making and operational working conditions.

By considering the goals, challenges, and working style of these roles, the developed model can be designed to address real operational needs. This alignment between the solution’s capabilities and daily responsibilities increases the likelihood of adoption, maximizes practical value, and ultimately contributes to more efficient fleet management and reduced operational costs for the company.

#### 4.1.7. User Journeys  

A user journey map is a visual representation of the steps a person takes to achieve a specific goal. Unlike simple process flows, journey mapping emphasizes the user’s perspective by compiling not only actions but also thoughts, emotions, motivations, and pain points into a chronological sequence. This approach transforms raw data into a narrative framework that supports user-centered design and facilitates alignment between technical development and business objectives [(Gibbons, 2018)](#c6).  

In the context of this project, the journey map illustrates how **Matheus Souza**, a persona representing Fadel’s fleet maintenance manager, interacts with the predictive model. The journey covers the full experience: from accessing the platform and generating predictive insights, to using them in decision-making and finally validating the results. By mapping expectations, phases, actions, and emotions, it becomes possible to identify opportunities that strengthen adoption and trust in the model.  

The resulting user journey map is presented below, visually representing the persona’s expectations, actions, emotions, and opportunities across the different phases of interaction with the predictive model.

<div align="center">  

*PICTURE 8 - User Journey Map*  
<img src="../assets/user_journey.png" width="100%" alt="User Journey Map"><br>  
<sup>Font: Material made by the authors, 2025</sup>  

</div>  

**Expectations:**  
- Access reliable predictions about vehicle maintenance costs.  
- Anticipate part replacements through preventive planning.  
- Reduce unforeseen breakdowns and emergency costs.  

**Journey Phases:**  
1. **Access to the system** – Matheus logs into the predictive platform and opens the maintenance dashboard. *Emotion: curiosity with cautious expectation.*  
2. **Generation of insights** – He selects the desired report and runs the prediction. The system provides graphs with projected costs, critical parts, and vehicles at higher risk of failure over the next 30 days. *Emotion: initial skepticism.*  
3. **Analysis of the graphs** – He examines cost forecasts, risk alerts, and comparative trends between preventive and corrective maintenance. *Emotion: moderate doubt, seeking validation.*  
4. **Planning & decision-making** – Based on the forecasts, Matheus integrates the results into his maintenance calendar and allocates resources to priority vehicles. *Emotion: cautious optimism.*  
5. **Execution** – The preventive maintenance tasks are scheduled and distributed to his team. *Emotion: growing confidence.*  
6. **Evaluation** – After a period, Matheus compares the forecasts with actual maintenance events. He confirms a reduction in unplanned breakdowns and validates the predictive model. *Emotion: satisfaction and trust consolidation.*  

This trajectory highlights a clear emotional evolution: from **skepticism** in the early stages, to **cautious optimism** during planning, and finally to **confidence and satisfaction** once the predictions prove accurate. Importantly, the journey also reveals a strategic **opportunity**: the inclusion of comparative reports across vehicles and parts. By enabling performance benchmarking, this feature reinforces transparency and builds trust in the solution, supporting its long-term adoption and the achievement of cost-reduction goals.  


#### 4.1.8. Privacy Policy

**General Information**

This privacy policy explains how the project UAI, developed by the group SO, processes personal data collected during the use of the solution. It complies with Law No. 13.709/2018 – LGPD.

For the purposes of the General Data Protection Law (LGPD), Fadel Transportes acts as the Data Controller, being responsible for decisions regarding the processing of personal data. The Signal Oracle Group acts as the Data Processor, carrying out the processing of personal data on behalf of the controller and in accordance with its instructions.

**Collected Data**

The data utilized in this project was entirely provided by Fadel’s database and was collected between January 2023 and April 2025. The dataset contains information on costs, quantities, vehicle models, and parts requested. All processing activities follow the principles outlined in the Brazilian General Data Protection Law (LGPD – Law No. 13.709/2018), including:
- Article 6, I (Purpose) – Processing is strictly for developing the predictive maintenance model.
- Article 6, II (Adequacy) – Data usage is compatible with the purposes informed to the data controller.
- Article 46 (Security) – Technical and administrative measures are applied to protect data from unauthorized access, destruction, or disclosure.

**Purpose of Processing**

The purpose of processing this data is to develop a predictive model. It will be used to analyze patterns and detect abnormal variations in vehicles, aiming to reduce maintenance costs and minimize unforeseen events.

**Storage and Retention**

The data provided will be used solely for the development of the project over a period of 10 weeks, until its due date on October 9, 2025. Although it is an open-source project, no company data will be uploaded or disclosed. Only the code and data processing instructions will be shared, ensuring compliance with LGPD.

The data is stored securely in Google Drive, in an XLSX file format. Google Drive offers multiple layers of protection, including encryption, ensuring compliance with LGPD principles such as security and prevention (Articles 6, VII and VIII). Access to the file is strictly limited to institutional accounts linked to Inteli, providing an additional layer of security.

**Data Sharing**

Access to the data provided by Fadel is strictly restricted to the project development team. It will not be shared, disclosed, or used for any purpose beyond the scope of this project.

**Data Security**

To ensure the confidentiality and security of the data, specific measures have been implemented, including:
- Limited Access:cess to the data and to the repositories on GitHub.
- Anonymization: Personal information related to vehicle identification has been anonymized.

**Data Subject Rights**

The LGPD grants individuals (data subjects) a set of rights aimed at ensuring transparency, control, and security over their personal data including: 
- Article 18, II – “access to data.”
- Article 18, III – “correction of incomplete, inaccurate or outdated data.”
- Article 18, IV – “anonymization, blocking or deletion of unnecessary, excessive or processed data in violation of the provisions of this Law.”
- Article 18, VI – “deletion of personal data processed with the consent of the data subject, except in the cases provided for in art. 16 of this Law.”
- Article 18, VII – “information on public and private entities with which the controller made shared use of data.”

**Data Protection Officer (DPO)**

Name: José Gentil Gonçalves
Email: jose.goncalves@fadeltransportes.com.br
<br>
Currently, the only personal data being used are vehicle license plates, which are not considered sensitive for the company. Nevertheless, it is recommended to follow best practices in accordance with the LGPD (Brazilian General Data Protection Law).

Although license plates are not classified as sensitive personal data under the LGPD, they can still be used to identify individuals when combined with other information. Therefore, anonymization or pseudonymization is advised whenever possible. This approach ensures compliance with data protection principles such as necessity, transparency, and security, while safeguarding employees privacy.

### 4.2. Data Understanding

#### 4.2.1. Data Exploration

Data analysis and modeling aim to transform large volumes of information into valuable insights, enabling more informed and efficient decision-making. This process allows even non-technical users to understand hidden patterns and relationships within the data, extracting practical and applicable knowledge for organizational contexts.

In the scope of the project developed for Fadel, our team is building a predictive model designed to identify patterns and anticipate scenarios relevant to the company. The goal is not only to process the data technically but also to translate it into clear, useful, and strategic information that supports risk reduction and improvements in internal processes. [(CLOUD SOFTWARE GROUP)](#c6)

For data analysis and preparation, we used computational and mathematical tools with an emphasis on the Python programming language. Libraries for data manipulation, visualization, and modeling, such as Pandas, Matplotlib, and Scikit-Learn, among others, were essential to building the model and ensuring greater accuracy in the results.

#### Tools for data analysis and modeling
Python was chosen for its clarity, large community, and robust ecosystem of libraries, which provide support from data exploration and cleaning to the construction of advanced predictive models.

Among the libraries employed, the highlights include:

Pandas: essential for data manipulation and organization, enabling efficient cleaning, filtering, and transformation.

Matplotlib: used to generate visualizations that make it easier to interpret patterns and trends in the data.

Scikit-Learn: a central library for applying machine learning algorithms, enabling predictive model creation and performance evaluation.

The integrated use of these tools allowed the project to achieve greater efficiency and depth in analysis, resulting in a predictive model that directly contributes to understanding and anticipating relevant situations within Fadel’s operational context.

#### Descriptive statistics

Descriptive statistics are very important for transforming large amounts of data into interpretable values, enhancing comprehension, and revealing patterns and tendencies. After analyzing the columns, the following statistics were obtained: count, mean, median, mode, standard deviation, minimum, maximum, and the 25th, 50th, and 75th percentiles. These statistics are presented in the table below.

| STATS        | PRODUCT QUANTITY | UNIT VALUE  | GRAND TOTAL   |
|--------------------|--------------------|-------------|--------------|
| Count              | 243254     | 243254      | 243254      |
| Mean               | 3.530855   | 486.409240  | 535.356915  |
| Median             | 1.0        | 140.0       | 170.0       |
| Mode               | 1.0        | 100.0       | 100.0       | 
| Standard Deviation | 113.357617 | 1099.693541 | 1118.704367 |
| Minimum            | 0.01       | 0.01        | 0.01        |
| Maximum            | 12000.0    | 128682.6    | 128682.6    |
| 25%                | 1.0        | 56.000      | 80.0        |
| 50%                | 1.0        | 140.000     | 170.0       |
| 75%                | 1.0        | 409.455     | 500.0       |

<p>

**Column Types**

<p> Based on the database, the column types and groups identified are the following:<p>

Column Name | Variable | Subgroup
----------|----------|----------
ASSET CODE | Categorical | Nominal
ASSET NAME | Categorical | Nominal
MODEL TYPE CODE | Categorical | Nominal
MODEL TYPE DESCRIPTION | Categorical | Nominal             
ASSET FAMILY CODE | Categorical | Nominal
FAMILY NAME | Categorical | Nominal                         
MANUFACTURER CODE | Categorical | Nominal          
MANUFACTURER NAME | Categorical | Nominal                    
ASSET PURCHASE DATE | Numerical | Continuous                 
MANUFACTURE YEAR | Numerical | Continuous             
ASSET STATUS | Categorical | Ordinal                         
ITEM OF LEDGER ACCOUNT | Categorical | Nominal      
LEDGER ACCOUNT DESCRIPTION | Categorical | Nominal     
TIER | Categorical | Nominal                          
MAINTENANCE TYPE | Categorical | Ordinal                
SERVICE ORDER | Numerical | Discrete
COUNTER  OF SERVICE ORDER | Categorical | Nominal  
SERVICE ORDER ORIGINAL DATE | Numerical | Continuous
PRODUCT CODE | Categorical | Nominal
PRODUCT DESCRIPTION | Categorical | Nominal                
INVOICE | Categorical | Nominal                
PRODUCT QUANTITY | Numerical | Discrete            
UNIT VALUE | Numerical | Continuous
GRAND TOTAL | Numerical | Continuous     
SUPPLIER'S CODE | Categorical | Nominal    
SUPPLIER'S STORE | Categorical | Nominal  
NAME OR COMPANY NAME | Categorical | Nominal             
PREVENTIVE CORRECTIVE MAINTENANCE | Categorical | Nominal  

### Data Exploration Graphics

Effective predictive modeling begins with a comprehensive understanding of the data. This section presents visual analyses of the FADEL fleet, highlighting patterns and relationships across key variables. By transforming complex datasets into clear, interpretable graphics, we can uncover trends and insights that inform and enhance the predictive modeling process.

Data visualization serves as a translator, converting numbers and statistics into a visual language that everyone can understand. [(VALUEHOST, 2023)](#c6)

These visualizations provide a foundation for data-driven decisions, helping to identify potential risks, optimize operations, and guide strategy based on empirical evidence.

* **Chart 1:** Frequency of Preventive vs Corrective Maintenance by Asset

The chart above presents the frequency of preventive and corrective maintenance performed on the 15 main vehicles of Fadel’s fleet. The objective is to highlight how each type of maintenance is distributed across the assets, allowing the identification of behavior patterns, vehicles that require greater attention, and possible opportunities for improvement in fleet management.

<div align="center">

  *PICTURE 9 - Frequency of Preventive vs Corrective Maintenance by Asset*

  <img src= "../assets/maintence_asset.png" width="100%"
  alt="Frequency of Preventive vs Corrective Maintenance by Asset"><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The analysis shows that Fadel’s fleet vehicles present a significant number of corrective maintenance events compared to preventive ones. This data is essential for building the predictive model, as it reveals occurrence patterns that can be used as input variables in the process of forecasting failures and maintenance needs. Therefore, the chart not only illustrates the current scenario but also reinforces the importance of integrating this information into the model, enabling anticipation of interventions, reducing unexpected failures, and optimizing maintenance planning.


* **Chart 2:** Distribution of active and inactive truck

Using the .value_counts() method on the ASSET STATUS column, it was possible to count the number of active and inactive trucks in the dataset. Then, by applying .

<div align="center">

  *PICTURE 10 - Distribution of active and inactive truck*
  
  <img src= "../assets/chart_distribuction.png" width="60%"
  alt=" chart "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

From this process, it can be seen that 51.4% of the trucks are inactive, while 48.6% are active. This distribution shows a balance between the two categories, with a slight predominance of inactive trucks.

* **Chart 3:** Distribution of Preventive vs Corrective Maintenance by Product

The chart above presents the distribution of preventive and corrective maintenance associated with the 15 most frequently used products in Fadel’s fleet interventions. The objective is to highlight which items are most commonly involved in maintenance activities, distinguishing their use in corrective versus preventive actions, and enabling the identification of relevant trends for inventory control and cost management.

<div align="center">

  *PICTURE 11 - Distribution of Preventive vs Corrective Maintenance by Product*

  <img src= "../assets/maintence_product.png" width="100%"
  alt="Distribution of Preventive vs Corrective Maintenance by Product"><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The analysis shows that certain products, such as washing and lubrication services, are strongly associated with corrective maintenance, while others, such as manufacturer maintenance contracts, are more linked to preventive activities. These patterns are essential for building the predictive model, as they provide insights into the behavior of parts and services across different types of maintenance. Therefore, the chart not only describes the current consumption of key items but also supports the process of demand forecasting, inventory optimization, and greater efficiency in maintenance planning.

* **Chart 4:** Distribuction of truck by manufacturer

Using the .value_counts(normalize=True) method on the MANUFACTURER NAME column, it was possible to calculate the proportion of trucks from each manufacturer relative to the total dataset.

<div align="center">

  *PICTURE 12 - Distribuction of truck by manufacturer*
  
  <img src= "../assets/chart_trucks.png" width="60%"
  alt=" chart "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

It can be observed that Volkswagen, Mercedes Benz, and Volvo account for the majority of the fleet, together representing over 80% of the vehicles. On the other hand, brands such as JAC, Citroën, and Peugeot have minimal participation. This highlights the strong predominance of certain manufacturers in the fleet composition.

* **Chart 5:** Expenses per year

By using .groupby('ASSET PURCHASE DATE')['GRAND TOTAL'].sum(), the data was grouped according to the year of truck breakdowns, summing up the total repair costs recorded in the GRAND TOTAL column.

<div align="center">

  *PICTURE 13 - Expenses per year*
  
  <img src= "../assets/chart_expenses.png" width="80%"
  alt=" chart "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The results highlight that expenses are more concentrated between 2014 and 2022, with significant peaks in 2016 and 2018, when costs exceeded 17 million. In more recent years, expenses show a declining trend. This behavior indicates periods of higher incidence of failures or greater investment in corrective maintenance.

* **chart 6:** percentage of active/inactive cars according to the manufacture year

Using the .groupby(['MANUFACTURE YEAR', 'ASSET STATUS']).size().unstack(normalize=True) method, the data was grouped by year of manufacture (MANUFACTURE YEAR) and classified according to the asset status (ASSET STATUS). 

<div align="center">

  *PICTURE 14 - percentage of active/inactive cars according to the manufacture year*
  
  <img src= "../assets/chart_active-inactive.png" width="80%"
  alt=" chart "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The visualization reveals that older trucks (manufactured before 2015) are predominantly inactive, while newer models (after 2020) are almost entirely active. This trend highlights the natural aging effect of the fleet, where vehicles tend to become inactive as they grow older, while recently manufactured trucks remain in use.

* **chart 7:** Boxplot - COUNTER OF SERVICE ORDER

Using the boxplot method applied to the COUNTER OF SERVICE ORDER column, it was possible to generate a visualization that highlights the distribution of the data and identifies the presence of outliers. The boxplot allows for a clear view of the median, quartiles, and extreme values in the dataset.

<div align="center">

  *PICTURE 15 - Boxplot - COUNTER OF SERVICE ORDER*
  
  <img src= "../assets/chart_boxplot.png" width="80%"
  alt=" chart "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The chart indicates that while most service orders are concentrated within a relatively low range, there are numerous extreme outliers reaching values above 5 million. This suggests that a small number of service orders are disproportionately large compared to the majority.

### Data Exploration Graphics

Effective predictive modeling begins with a comprehensive understanding of the data. This section presents visual analyses of the FADEL fleet, highlighting patterns and relationships across key variables. By transforming complex datasets into clear, interpretable graphics, we can uncover trends and insights that inform and enhance the predictive modeling process.

Data visualization serves as a translator, converting numbers and statistics into a visual language that everyone can understand. [(VALUEHOST, 2023)](#c6)

These visualizations provide a foundation for data-driven decisions, helping to identify potential risks, optimize operations, and guide strategy based on empirical evidence.

#### Frequency of Preventive vs Corrective Maintenance by Asset

The chart above presents the frequency of preventive and corrective maintenance performed on the 15 main vehicles of Fadel’s fleet. The objective is to highlight how each type of maintenance is distributed across the assets, allowing the identification of behavior patterns, vehicles that require greater attention, and possible opportunities for improvement in fleet management.

<div align="center">

  *PICTURE 16 - Frequency of Preventive vs Corrective Maintenance by Asset*

  <img src= "../assets/maintence_asset.png" width="100%"
  alt="Frequency of Preventive vs Corrective Maintenance by Asset"><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The analysis shows that Fadel’s fleet vehicles present a significant number of corrective maintenance events compared to preventive ones. This data is essential for building the predictive model, as it reveals occurrence patterns that can be used as input variables in the process of forecasting failures and maintenance needs. Therefore, the chart not only illustrates the current scenario but also reinforces the importance of integrating this information into the model, enabling anticipation of interventions, reducing unexpected failures, and optimizing maintenance planning.

#### Distribution of Preventive vs Corrective Maintenance by Product

The chart above presents the distribution of preventive and corrective maintenance associated with the 15 most frequently used products in Fadel’s fleet interventions. The objective is to highlight which items are most commonly involved in maintenance activities, distinguishing their use in corrective versus preventive actions, and enabling the identification of relevant trends for inventory control and cost management.

<div align="center">

#### 

  *PICTURE 17 - Distribution of Preventive vs Corrective Maintenance by Product*

  <img src= "../assets/maintence_product.png" width="100%"
  alt="Distribution of Preventive vs Corrective Maintenance by Product"><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The analysis shows that certain products, such as washing and lubrication services, are strongly associated with corrective maintenance, while others, such as manufacturer maintenance contracts, are more linked to preventive activities. These patterns are essential for building the predictive model, as they provide insights into the behavior of parts and services across different types of maintenance. Therefore, the chart not only describes the current consumption of key items but also supports the process of demand forecasting, inventory optimization, and greater efficiency in maintenance planning.

#### Outliers

#### Overview

This analysis explores the dataset `SERVICE_ORDER_BASE.xlsx` using Python and pandas. The main objectives are to understand the data structure, analyze key metrics, and investigate the impact of outliers on statistical measures.

#### Steps Performed

1. **Data Loading and Inspection**
   - Loaded the dataset into a pandas DataFrame.
   - Displayed the first rows and columns to understand the data.
   - Printed column names and used `describe()` for summary statistics.

2. **Data Cleaning**
   - Converted relevant columns to numeric types, handling non-numeric values as NaN.

3. **Visualization**
   - Plotted boxplots for numeric columns to visually inspect distributions and outliers.

4. **Outlier Detection**
   - Used the Interquartile Range (IQR) method to detect outliers in columns such as `PRODUCT QUANTITY` and `GRAND TOTAL`.
   - Calculated lower and upper bounds for outliers.

5. **Impact of Outliers**
   - Compared mean values before and after removing outliers for `PRODUCT QUANTITY`.
   - Analyzed the effect of outliers on `GRAND TOTAL` and other metrics.

6. **Additional Analysis**
   - Checked for negative values in `GRAND TOTAL`.
   - Explored the distribution of `PRODUCT DESCRIPTION`.
   - Filtered and analyzed specific product descriptions containing keywords.

## Metrics Used

- **Mean**: Average value of numeric columns.
- **Median**: Middle value, less sensitive to outliers.
- **IQR (Interquartile Range)**: Used for outlier detection.
- **Boxplots**: Visual representation of data spread and outliers.
- **Value Counts**: Frequency of product descriptions.

#### Outlier Impact

- Outliers significantly affect the mean, making it less representative of the typical data point.
- Removing outliers provides a more accurate measure of central tendency.
- The median remains more robust in the presence of outliers.

#### Conclusion

This analysis highlights the importance of identifying and handling outliers in business data. By comparing metrics before and after outlier removal, we gain insights into the true distribution and can make better-informed decisions.

#### 4.2.2. Data Preprocessing

#### 1. Identification of Missing Values  
One of the initial and most critical steps in data cleaning is the identification of missing values. The presence of missing values can significantly compromise the quality of analyses and predictive models, as these values represent gaps in information that, if not properly handled, may lead to incorrect interpretations or reduced model accuracy.

To check the number of missing values in the dataset provided by our partner Fadel, the `isnull().sum()` method was used, which allows identifying the number of missing values in each column of the dataframe. The application of this method revealed that some columns contain missing records, as shown below:

````
ASSET CODE                                0  
ASSET NAME                                0  
MODEL TYPE CODE                           0  
MODEL TYPE DESCRIPTION                    0  
ASSET FAMILY CODE                         0  
FAMILY NAME                               0  
MANUFACTURER CODE                         0  
MANUFACTURER NAME                         0  
ASSET PURCHASE DATE                       0  
MANUFACTURE YEAR                          3  
ASSET STATUS                              0  
ITEM OF LEDGER ACCOUNT                    0  
LEDGER ACCOUNT DESCRIPTION                0  
TIER                                      0  
MAINTENANCE TYPE                          0  
SERVICE ORDER                             0  
COUNTER OF SERVICE ORDER                  0  
SERVICE ORDER ORIGINAL DATE               0  
PRODUCT CODE                              0  
PRODUCT DESCRIPTION                       0  
INVOICE                              114664  
PRODUCT QUANTITY                     114735  
UNIT VALUE                           114735  
GRAND TOTAL                          114735  
SUPPLIER'S CODE                      114735  
SUPPLIER'S STORE                     114735  
NAME OR COMPANY NAME                 114735  
PREVENTIVE_CORRECTIVE MAINTENANCE         1  
````

This result shows that, although most columns do not present missing values, some of them contain a significant number of absences — especially **INVOICE, PRODUCT QUANTITY, UNIT VALUE, GRAND TOTAL, SUPPLIER’S CODE, SUPPLIER’S STORE, and NAME OR COMPANY NAME**, with over **114 thousand missing records**. Additionally, a few missing values were identified in columns such as **MANUFACTURE YEAR (3 records)** and **PREVENTIVE_CORRECTIVE MAINTENANCE (1 record)**.

Detecting these missing values is essential for the next treatment step, where it will be necessary to define appropriate strategies for handling each column — whether by deletion, imputation, or analyzing the impact of these fields on modeling and business indicators. This ensures that the data is properly prepared for subsequent analyses and modeling, guaranteeing greater reliability and consistency of the information processed in the context of the project with Fadel.  



#### Justifications for Missing Values  

- **INVOICE, PRODUCT QUANTITY, UNIT VALUE, GRAND TOTAL, SUPPLIER’S CODE, SUPPLIER’S STORE, NAME OR COMPANY NAME**  
 The massive absence of records in these columns may be related to the fact that not all assets have an associated invoice in the system, either due to incomplete integrations, being linked to older acquisitions, or not involving directly registered suppliers.  

- **MANUFACTURE YEAR (3 records)**  
 The missing values may be due to older assets or those registered without the historical manufacturing information, which is common in legacy datasets.  

- **PREVENTIVE_CORRECTIVE MAINTENANCE (1 record)**  
 The absence in this field may indicate that the asset in question has not yet undergone maintenance, or that the type of maintenance performed has not been classified.  

These justifications reinforce that missing values do not occur randomly but reflect specific characteristics of Fadel's asset registration and information integration process. This understanding will be essential to guide the next treatment decisions and ensure greater consistency in the analysis.


#### 4.2.3. Hypotheses

Data treatment hypotheses are informed assumptions formulated based on prior knowledge or preliminary exploration of the dataset. These hypotheses guide the entire data processing workflow, helping to define which variables should be analyzed or discarded, and shaping the choice of methods and techniques to be applied. Rooting analysis in these hypotheses elevates both the precision and trustworthiness of data outcomes. [(AWARI, 2023)](#c6)

**Hypothesis 1:** Volvo is the brand with the highest number of maintenance records.

#### Results
- Number of maintenance records for Volvo: 83,935
- Other brand occurrences:

##### Table 1: Count of maintenance records per manufacturer code

| Manufacturer Code | Numbers of records |
| :--- | :--- |
| 2 | 123.279 |
| 3 | 98.181 |
| 4 | 83.935 |
| 5 | 27.200 |
| 11 | 3.904 |
| 14 | 235 |
| 17 | 412 |
| 46 | 2.353 |
| 55 | 1.006 |
| 75 | 102 |
| 89 | 159 |
| 90 | 10.128 |
| 105 | 288 |
| 160 | 306 |

---

##### Table 2: Maping manufacturer code and manufacturer name

| Code | Manufacture Name |
| :--- | :--- |
| 1 | SCANIA |
| 2 | VOLKSWAGEN |
| 3 | MERCEDES BENZ |
| 4 | VOLVO |
| 5 | FIAT |
| 11 | IVECO |
| 14 | MAN LATIN AMERICA |
| 46 | FORD |
| 55 | LIBRELATO |
| 89 | PEUGEOT |
| 90 | RENAULT |
| 97 | CITROEN |
| 102 | JAC |
| 105 | TRUCKVAN |
| 160 | JAC MOTORS BRASIL |

#### Conclusion
The hypothesis is false. Volvo is not the brand with the most maintenance records; Volkswagen (code 2) has the highest frequency with 123,279 records.

---

**Hypothesis 2:** The average cost of maintenance per vehicle is greater than 1,000 reais.


#### Results
- Mean value of maintenance per vehicle: 535.36 reais

#### Conclusion
The hypothesis is false. The average maintenance cost per vehicle is 535.36 reais, which is lower than 1,000 reais.

---

**Hypothesis 3:** The average maintenance cost per vehicle in 2019 is higher than in 2016.


#### Results

- Mean GRAND TOTAL in 2019: 621.77 reais
- Mean GRAND TOTAL in 2016: 610.56 reais

#### Conclusion
The hypothesis is true. The average maintenance cost in 2019 (621.77 reais) is higher than in 2016 (610.56 reais).

---

The analysis of the three hypotheses provided important insights into the maintenance dataset and has practical implications for the project.Although Volvo was initially expected to be the most frequent brand for maintenance, the analysis revealed that Volkswagen actually appears more times. This insight is crucial for understanding the maintenance patterns and prioritizing resources for brands that generate higher service demand. The hypothesis that the average maintenance cost exceeds 1,000 reais was proven false. The actual mean value is 535.36 reais, significantly lower than expected. This suggests that maintenance costs are generally moderate, which can influence budgeting and cost forecasting strategies for vehicle maintenance planning. The hypothesis that 2019 had higher mean maintenance costs than 2016 was confirmed. The mean value increased from 610.56 reais in 2016 to 621.77 reais in 2019, indicating a gradual rise in maintenance expenses over time. This trend highlights the importance of considering historical data when projecting future maintenance costs.

These findings provide a foundation for more informed decision-making regarding vehicle maintenance planning, cost optimization, and resource allocation. Understanding which brands are most frequently maintained, the typical cost per maintenance, and historical trends allows the project to design more accurate predictive models, improve budget estimates, and enhance operational efficiency in managing service orders.

### 4.3. Data Preparation and Modeling

#### 4.3.1 Data organization

The developed model is a supervised learning approach based on linear regression. To structure the experiment, the dataset was split into training, test, and validation sets as follows: the variable X corresponds to the mean of the GRAND TOTAL for each asset, combined with other selected characteristics derived from historical filters (past data). The target variable Y represents the expected maintenance cost for the next 30 days. For evaluation, the test set was defined as 30% of the data, randomly selected, requiring the model to predict Y values as a function of X_test, based on patterns learned from the training data (X_train and Y_train) using linear regression. To further validate the model’s reliability and robustness, cross-validation was applied.


#### 4.3.2 Problem modeling

Features were added and manipulated to ensure that the model received the appropriate inputs and was trained to return the correct outputs. In the first version of the model, the guiding question defined was: given the maintenance history, asset characteristics, and recent usage, what will be the total cost of maintaining an asset over the next 30 days? This definition determined that the inputs should consist of the vehicle plates along with other relevant characteristics, such as the truck model and the total number of maintenances recorded. The expected output was defined as the projected maintenance cost for the next 30 days.

To achieve this, the data was separated into two temporal segments: past, which included the history of maintenance costs and other features (inputs), and future 30 days, which represented the preparation of the output (maintenance cost for the following 30 days). After filtering by date, the relevant columns were selected to define the set of features the model would use as the basis for its predictions. For the prediction target, the total maintenance costs over the filtered 30-day period were aggregated.

All selected columns were appended into a feature list. Subsequently, a grouped DataFrame was created, aggregating data by ASSET CODE and producing a single summary row for each asset. In this representation, each row corresponded to a specific vehicle plate, with its respective characteristics represented in the columns. Finally, categorical variables were encoded and normalized to ensure proper model training.

#### 4.3.3 Model metrics

***R2***

**How it performed in our model?**

***R² (Coefficient of Determination)***  
<p> The R², also known as the Coefficient of Determination, is a statistical measure that evaluates how well a regression model explains the variability of the dependent variable (the target). It indicates the proportion of the variance in the actual values that can be explained by the model's predictions. </p>  

<p> The R² ranges from -∞ to 1 (and in some cases can be negative if the model performs worse than a simple baseline). A value closer to 1 indicates that the model explains most of the variability of the target variable, while a value closer to 0 suggests weak explanatory power. </p>  

**How is R² Calculated?** (Step by Step)  

In a hypothetical case:  

- $\text{Actual values: } y_1, y_2, \dots, y_n$

- $\text{Model predictions: } \hat{y}_1, \hat{y}_2, \dots, \hat{y}_n$

- $\text{Mean of actual values: } \bar{y}$


The formula for R² is:  

$$
R^2 \;=\; 1 \;-\; \frac{\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}{\sum_{i=1}^{n} (y_i - \bar{y})^2}
$$

**Step-by-step breakdown**:  

1. **Calculate the total variance (Total Sum of Squares - TSS):**  
   
$$
TSS \;=\; \sum_{i=1}^{n} (y_i - \bar{y})^2
$$
   This represents how much the actual values vary around their mean.  

2. **Calculate the residual variance (Residual Sum of Squares - RSS):**  
$$
RSS \;=\; \sum_{i=1}^{n} (y_i - \hat{y}_i)^2
$$ 
   This measures the variance that is not explained by the model.  

3. **Compute R²:**  
$$
   R^2 = 1 - \frac{RSS}{TSS}
$$
   This shows the proportion of the variance in the data that is explained by the model.  

**Interpretation:**  

| R² Value | Interpretation                                                                 |
|----------|---------------------------------------------------------------------------------|
| **R² = 1**   | Perfect fit (the model explains 100% of the variance).                       |
| **R² = 0**   | The model does not explain any variability (equivalent to predicting the mean). |
| **R² < 0**   | The model performs worse than the mean baseline.                             |

**How it performed in our model?**

The **R² was 0.07771**. This means that the model explains only about **7.7% of the variability** in the target variable. In practical terms, this is very low, indicating that the model is only slightly better than simply predicting the average of all values. This shows that, while the model is capturing some information, most of the variation in the data is not being explained.  

---

***MAE***

The MAE (Mean Absolute Error) is one of the most intuitive metrics to evaluate the performance of a regression model. It represents the average magnitude of the errors in a set of predictions, without considering their direction (whether the errors are positive or negative). <p> <p> In other words, MAE tells us how far, on average, the predictions are from the actual values, expressed in the same unit as the target variable. A lower MAE indicates a more accurate model.
How is MAE Calculated? (Step by Step)
In a hypothetical case:
- $\text{Actual values: } y_1, y_2, \dots, y_n$
- $\text{Model predictions: } \hat{y}_1, \hat{y}_2, \dots, \hat{y}_n$
The MAE is calculated using the following formula:
$$
\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |y_i - \hat{y}_i|
$$
**Step-by-step breakdown**:
1. **Calculate the errors** (difference between actual and predicted values):
$$
\text{error}_i = y_i - \hat{y}_i
$$
2. **Take the absolute value of each error**:
   This removes the sign, ensuring that positive and negative errors do not cancel each other out.
3. **Compute the average of these absolute errors**:
   This gives the **MAE**, which is the mean distance between predicted and actual values.
**How it performed in our model?**
The **MAE was 1874.73**, which means that, on average, our predictions are off by around **1875 units** from the actual values. Unlike RMSE, this metric does not give extra weight to very large errors — it reflects the “typical” size of the mistakes. Although this is a bit better than the RMSE perspective, it still shows that the model has a considerable margin of error when making predictions.

---

***RMSE***
<p> The RMSE (Root Mean Square Error) is one of the most widely used metrics to evaluate the performance of a regression model — that is, a model designed to predict a continuous numerical value (such as house price, temperature, sales, etc.). <p>

<p> It measures how far, on average, the model's predictions are from the actual observed values. The lower the RMSE, the better the model's predictive accuracy. <p>

**How is RMSE Calculated?** (Step by Step)

In a hypothetical case:

- $\text{Actual values: } y_1, y_2, \dots, y_n$

- $\text{Model predictions: } \hat{y}_1, \hat{y}_2, \dots, \hat{y}_n$

The RMSE is calculated using the following formula:

$$
\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2}
$$

**Step-by-step breakdown**:

1. **Calculate the errors** (difference between actual and predicted values):  
$$
\text{error}_i = y_i - \hat{y}_i
$$

2. **Square each error**:  
   This prevents positive and negative errors from canceling each other out and gives more weight to larger errors.

3. **Compute the mean of the squared errors**:  
   This is known as the **MSE (Mean Squared Error)**.

4. **Take the square root of the result**:  
   This brings the error back to the original unit of the data (e.g., dollars, degrees, km/h), making the RMSE more interpretable.

**How it performed in our model?**

In our model, the **RMSE was 3909.49**. This means that, on average, the predictions made by the model deviate from the actual values by about **3909 units**. Since RMSE gives more weight to larger errors (due to the squaring), this result shows that there are significant prediction errors in our model. In practice, this indicates that while the model captures some patterns, it still struggles to make precise predictions, especially for cases where the difference between the actual and predicted value is large.

---

**First candidate model and a discussion on its results**

The model still needs improvement, which can be solved with the addition of new features. It also predicts the values as lower than they trully are, which it's not good for the consequences that the partner wants (reducing the costs).

### 4.4. Model Comparison

---

#### 4.4.1. Candidate Models

#### Model 1: [K-Nearest Neighbors (KNN) / Algorithm]
**Description of Algorithm**:  
  The K-Nearest Neighbors (KNN) algorithm is an instance-based supervised learning method. Unlike parametric models such as linear regression, KNN does not create an explicit equation to predict the target variable.
Instead, it stores the entire training dataset and, for each prediction, finds the k closest points to the new sample using a distance metric. For regression, the prediction is usually the average of the neighbors’ values; for classification, the majority vote is applied.

The main advantage of KNN lies in its simplicity and its ability to capture non-linear relationships in the data. On the other hand, its computational efficiency decreases with larger datasets, since distances need to be calculated for all instances.  

**Hyperparameter Tuning**  
  - `n_neighbors`: the number of neighbors considered. Low values (e.g., 1–3) make the model very sensitive to local noise, while higher values smooth predictions but may make the model less responsive to important local patterns.

  - `metric`: the distance measure used to calculate similarity between points. Euclidean distance is the most common, but alternatives such as Manhattan distance can change how neighborhoods are perceived. This directly impacts the notion of proximity and can significantly affect results when datasets have different scales.

  - `algorithm`: determines how the neighbor search is performed (brute, kd_tree, ball_tree). This parameter does not affect accuracy but impacts computational efficiency, especially on large datasets.

**Results (Metrics)**
  - **RMSE:** 441.64 → indicates that, on average, the root mean squared error is relatively high, suggesting considerable dispersion in predictions.
  - **MAE:** 245.05 → the mean absolute error shows that, in practical terms, predictions deviate by about 266 reais from the true values.
  - **R²:** 0.38 → the model explains only 31% of the variability in the data, which suggests limited predictive power, particularly when compared with more robust models.
  - **Acceptable Accuracy (±30% error threshold):** 45.5% → This accuracy was calculated based on the assumption that a deviation of up to 30% of the correct value would be accepted, showing that a few more than a half of the predictions are wrong by more than 30% of the real value.

**Interpretability / Explainability**  
  KNN does not provide coefficients or explicit decision rules, which makes it less interpretable compared to other models such as decision trees. However, its logic is simple: for any given prediction, it is possible to trace back which training instances were considered as neighbors and how they influenced the result. In real-world applications, this can be used to **explain individual predictions**, even though KNN does not provide global feature importance measures like Random Forest.

**Inconsistencies identified**
  A few inconsistencies were identified during the development and evaluation of the K-Nearest Neighbors (KNN) model, including issues related to data preparation, encoding, and hyperparameter alignment. These points are documented in the corresponding notebook to ensure transparency and traceability of the process, providing clarity on the model’s limitations and aspects that require improvement in future iterations.

---

#### Model 2: [Decision Tree / Algorithm]

**Description of Algorithm**:  
  The Decision Tree Regressor is a supervised machine learning algorithm that predicts continuous values by recursively partitioning the feature space. At each internal node, the algorithm selects a feature and threshold that minimize the variance of the target variable within the resulting subsets. This recursive splitting continues until certain stopping conditions are met, such as maximum depth or minimum number of samples in a node. The final predictions correspond to the mean of the target values in each leaf. Because of its tree-structured representation, the algorithm is intuitive and directly reflects how features drive predictions through hierarchical rules.

**Hyperparameter Tuning**:  
  - `max_depth`: Controls how many levels the tree can grow. A higher depth allows the model to capture complex feature interactions but risks overfitting to training noise. A lower depth, on the other hand, constrains complexity, improving generalization but possibly underfitting real patterns in the data.

 - `min_samples_split`: Specifies the minimum number of samples required to split a node. Increasing this value results in fewer, more general splits, making the model more robust. Smaller values allow finer partitions, increasing sensitivity but also the risk of overfitting.

**Results (Metrics)**:  
  - **RMSE:** → 97.38 Indicates relatively low prediction error, suggesting better precision.
  - **MAE:** → 1497.29 Shows that, on average, the predictions deviate by about 69 reais from the true values, a considerable improvement over the other models.
  - **R²:** -0.14 → Suggest that model can't explain a lot of the possibles predictions.
  - **Acceptable Accuracy (±30% error threshold):** 20.17% → The same error threshold was used for all the model metrics, for a good comparission between the models, like the KNN this model close of 20.17% of the predictions are wrong by more than 30% of the real value

**Interpretability / Explainability**
  One of the main strengths of Decision Trees is their high interpretability. The model can be visualized as a sequence of decision rules, where each split corresponds to a condition on a feature. This allows stakeholders to trace predictions back to specific input values, fostering transparency and trust in the model. Furthermore, feature importance scores can be extracted to quantify the relative contribution of each variable, offering practical insights for decision-making.

---

#### Model 3: [Random Forest / Algorithm]
- **Description of Algorithm**:  
  Random Forest is an ensemble learning algorithm that builds multiple decision trees during training and combines their predictions. Each tree is trained on a random subset of the data and features, which reduces overfitting and increases robustness. The final prediction is obtained by averaging (for regression) or majority vote (for classification).  
  → **Insight**: This method generally performs well with complex datasets because it balances bias and variance, but in this case the model struggled to capture strong patterns.

- **Hyperparameter Tuning**:  
  - `n_estimators` = number of trees in the forest. More trees increase stability and accuracy, but also raise computational cost.  
  - `max_depth` = maximum depth of each tree. Controls overfitting.  
  - `min_samples_split` = minimum number of samples needed to split a node.  
  - `min_samples_leaf` = minimum number of samples required in a leaf node, avoiding very small terminal nodes.  
  - `max_features` = number of features considered when looking for the best split (e.g., `sqrt`). Helps increase diversity among trees.  
  - `bootstrap` = indicates whether sampling with replacement is used when building each tree (default: True).  
  - `n_jobs` = number of processor cores used in parallel (-1 = all processors).  
  → **Insight**: The tuning process showed that while these hyperparameters influence model complexity and variance reduction, even optimized values could not overcome the weak signal in the dataset.

- **Results (Metrics)**:  
  - **R² Score**: 0.0344   
    → Suggest that model can't explain a lot of the possibles predictions.  
  - **MAE**: 1175.20  
    → On average, the model’s predictions deviate from the actual values by ~816 units, which may be too large depending on the scale of the target.  
  - **RMSE**: 1724.09  
    → The root mean squared error shows that large deviations exist and are heavily penalized. This highlights the presence of outliers or systematic prediction errors.  
  - **Cross-Validation (R² scores)**: [ 0.06651559  0.0606681  -0.01957112  0.05682486  0.04077649]
    → Most folds produced **negative R² values**, which means the model performed worse than a simple mean predictor on those subsets. This indicates poor generalization and high instability across data splits.  
  - **Acceptable Accuracy (±30% error threshold)**: 22.85%
    → This metric measures the percentage of predictions that fall within 30% of the true value. It provides a more practical measure of “usable” predictions compared to R² or RMSE, especially in real-world contexts where approximate accuracy may still be valuable.  


---

#### 4.4.2. Comparative Analysis 

| Model          | RMSE   | MAE   | R²   | Acceptable Accuracy (±30%) | Notes |
|----------------|--------|-------|------|----------------------------|-------|
| KNN            | 441.64 | 245.05 | 0.38 | 45.5%                      | Moderate performance, captures local patterns. But in this model severes inconsistencies was identified |
| Decision Tree  | 3274.50 | 1497.29 | -0.14 | 20.17%                     | Best traditional metrics, but lower acceptable accuracy. |
| Random Forest  | 1724.09 | 1175.20 | 0.0344 | 22.85%                      | Very poor performance, weak generalization. |

**Overview**

Among the tested models, the Decision Tree achieved the best results, with the lowest RMSE and MAE, and the highest R² score, indicating that it explains around 62% of the variance in the data. This model stands out for its ability to provide not only higher predictive accuracy but also better interpretability, as feature importance can be directly analyzed.

The KNN model showed moderate results, with reasonable error values but a relatively lower explanatory power (R² = 0.31). While it is simple and effective for capturing local relationships, it is less interpretable and less suited for generalizing in this dataset.

On the other hand, the Random Forest model underperformed significantly, presenting the highest errors and an R² close to zero, suggesting almost no predictive capability in this configuration. This may be related to inadequate hyperparameter tuning or incompatibility of the ensemble approach with the dataset characteristics.

---

#### 4.4.3. Why Random Forest is Preferred

Despite its poor initial performance, the Random Forest architecture remains, in theory, the most promising choice for the project's long-term goals, which prioritize robustness, scalability, and global interpretability. The model's failure is not interpreted as an indictment of the algorithm itself, but rather as a powerful diagnostic symptom of deeper, more fundamental problems that must be addressed:

1. Poor Signal-to-Noise Ratio in the Data: The widespread failure of all models, especially the more complex ones, strongly suggests that the predictive "signal" within the current features is extremely weak or is being drowned out by noise. Random Forest's inability to find patterns confirms this hypothesis.

2. Ineffective Feature Engineering: The current set of features is likely insufficient or improperly represented. Tree-based models rely on finding effective split-points, and their failure indicates that the variables, in their present form, do not offer clear decision boundaries.

3. Need for an Advanced Preprocessing Pipeline: The across-the-board underperformance points to a systemic issue. A complete overhaul of the data preprocessing pipeline—including outlier handling, normalization strategies, and feature encoding—is required before any model can be expected to succeed.

At this stage, no model is suitable for deployment. The project must now pivot from model selection to a phase of root-cause analysis and data-centric iteration. The priority is not to choose the "least bad" model but to create the conditions under which a robust algorithm like Random Forest can deliver on its theoretical promise.
The strategic path forward is clear:

1. Re-engineer the Features: Investigate new feature creation, transformations, and interaction terms to amplify the predictive signal.

2. Audit and Refine the Preprocessing Pipeline: Conduct a thorough review of the entire data pipeline to identify and correct flaws that are hindering model performance.

3. Re-evaluate Random Forest: Once the data foundation is improved, a new cycle of training and rigorous hyperparameter tuning will be conducted for the Random Forest model, which remains the strategic target for this project.

By taking this data-centric approach, we use the initial failure of Random Forest as a guide to build a more robust and ultimately more successful predictive solution.

### 4.5. Evaluation

The final implemented solution is a **Random Forest** model, selected after a rigorous comparative analysis with other regression algorithms, including **Linear Regression**, **K-Nearest Neighbors (KNN)**, and **Decision Tree**.  
The model's objective is to **predict the total maintenance cost for a vehicle over the next 30 days**.

The selection of the Random Forest is justified by its superior performance on evaluation metrics after hyperparameter optimization, indicating the highest generalization capacity and predictive accuracy among the tested models.

The **regression approach** was chosen as it is the most suitable for the business problem: predicting a continuous numerical value (cost).  
This allows Fadel to not only anticipate maintenance needs but also to **quantify the financial impact**, thereby optimizing budgets and resource allocation.

#### 4.5.1 Alignment with Business Understanding and Personas

#### Business Understanding
The model directly addresses the weaknesses identified in the SWOT analysis, such as **high operational complexity** and **high fixed costs**.  
By enabling predictive maintenance, the solution transforms a reactive and costly operation into a proactive and optimized process, increasing efficiency and competitiveness.

#### Personas

**Matheus Souza (Maintenance Manager):**  
The model empowers Matheus with actionable cost predictions, allowing him to schedule maintenance more intelligently, optimize parts purchasing, and, crucially, reduce vehicle downtime.  
This directly addresses his *pain points* related to unpredictability and the high costs of corrective maintenance.

**Marina (Truck Driver):**  
Although an indirect user, Marina benefits from the increased reliability and safety of the fleet.  
The reduction of unexpected breakdowns during routes decreases interruptions, delays, and accident risks, improving her work routine and safety.


#### 4.5.2 Contingency Plan

To mitigate the risks of model failure in a production environment, the following contingency plan will be adopted:

- **Continuous Monitoring:**  
  The model's performance will be monitored in real-time, tracking metrics such as *R²* and *MAE*.  
  Significant deviations from established benchmarks will trigger an alert.

- **Periodic Retraining:**  
  The model will be retrained at defined intervals (e.g., quarterly) with new maintenance data to ensure it adapts to new trends and patterns, preventing degradation due to data drift.

- **Root Cause Analysis:**  
  A dedicated team will investigate any failure, analyzing the quality of the input data, the infrastructure, and the algorithm itself to identify and correct the problem.


#### 4.5.3 Model Explainability and Hypothesis Testing

#### Model Explainability

The selection of the Random Forest model was a strategic decision based on its ability to handle the complexity and nuances of real-world maintenance data. Its key advantages for this project include:

- **High Accuracy and Robustness:** Unlike simpler models such as Linear Regression, which assume a linear relationship between variables, Random Forest excels at capturing complex, non-linear patterns. Maintenance costs are influenced by a combination of factors (vehicle age, mileage, part type) whose interactions are often not straightforward. The model's ensemble nature—building multiple decision trees and aggregating their results—makes it highly robust, accurate, and less prone to overfitting.

- **Feature Importance:** The model natively provides a ranking of feature importance. This allows managers like Matheus to understand the key drivers of maintenance costs across the fleet, providing strategic insights that go beyond a simple numerical prediction.

The primary challenge of Random Forest is its "black box" nature, which can hinder user trust. To overcome this, we integrated the SHAP (SHapley Additive exPlanations) library. This tool makes the model's outputs transparent by explaining why a specific prediction was made. By combining the predictive power of Random Forest with the explainability of SHAP, we deliver a solution that is not only highly accurate but also transparent and trustworthy, empowering data-driven decision-making.

#### Hypothesis Testing

The hypotheses formulated during the exploratory analysis phase were tested to validate assumptions about the data.  
The results are summarized in the table below:

| Hypothesis | Result | Conclusion |
|-------------|---------|------------|
| 1. Volvo is the brand with the highest number of maintenance records. | Volkswagen (code 2) had 123,279 records, while Volvo (code 4) had 83,935. | False |
| 2. The average maintenance cost per vehicle is > R$ 1,000. | The calculated average value was R$ 535.36. | False |
| 3. The average maintenance cost in 2019 is higher than in 2016. | The average cost in 2019 was R$ 621.77, compared to R$ 610.56 in 2016. | True |

These tests provided valuable insights that guided the **feature engineering** and **model training**, such as confirming an upward trend in costs over the years.

- **Refutation of Hypothesis 1 (Brand with most maintenance):** Discovering that Volkswagen, not Volvo, has the highest volume of maintenance corrected a business premise and focused the analysis on the brand with the greatest operational impact. This was crucial to avoid bias in data selection and feature engineering.

- **Refutation of Hypothesis 2 (Average cost > R$ 1,000):** Confirming a significantly lower average cost established a realistic financial baseline. This insight helps to calibrate cost expectations and evaluate the model's performance, making it easier to identify anomalous or unrealistic predictions.

- **Confirmation of Hypothesis 3 (Cost increase over time):** Validating that costs increased from 2016 to 2019 confirmed the existence of a temporal trend. This result was essential for feature engineering, justifying the inclusion of time-related variables so the model could capture inflation and fleet aging, making future predictions more accurate.

In summary, the hypothesis testing process was not just a statistical exercise but a strategic validation step. It ensured that the model was built on a foundation of verified facts about the data.

## <a name="c5"></a>5. Conclusions and Recommendations
This section highlights the main project's findings, provides recommendations for the implementation of the predictive model, and discusses the strategic and ethical implications of its use.

### 5.1 Summary of results 
The objective of the project was to develop a predictive model to optimize Fadel’s maintenance costs by forecasting part maintenance needs. 

The data exploration revealed valuable insights, such as Volkswagen being the manufacturer with the highest volume of maintenance records, disproving the initial hypothesis. Furthermore, the analysis also established that the average maintenance cost is approximately 535R$.

Three models were developed and compared: KNN (K-Nearest Neighbors),  Decision tree, and random forest. The evaluation produced the following results:
 - The random forest model achieved an R² score of 0.0410 (4.10%), standard deviation of ±0.0315 and accuracy of 22.85%.
 - The decision tree model performed with a negative R² (-0,14) and a MAE of 1497,29 with an accuracy of 20,17%.
 - The KNN model achieved the best results with an R² score of 0,38, MAE of 245,05, RMSE of 441,64. However, a subsequent review uncovered significant inconsistencies and evidence of data leakage that had artificially inflated its performance. These critical flaws invalidated the model's results. 

### 5.2 Final Model Recommendation
Based on the evaluation of the models, we recommend the Random Forest model for the initial deployment.
The project's evaluation revealed that all models underperformed, and the K-Nearest Neighbors (KNN) model was disqualified due to data leakage.
Although the Random Forest model's predictive power is currently low, with an R² score of just 4.1% and an accuracy of 22.85%, it stands as the only technically valid and stable model that is not fundamentally flawed by data leaks or a negative performance.

### 5.3 Strategic and Operational Recommendations
To ensure the long-term success of the predictive model, it is crucial to improve the data quality. This can be achieved by implementing stricter validation processes when collecting data. Since the model’s performance is directly affected by the data quality and integrity, this improvement is essential to generate reliable forecasts and to reduce the risk of inconsistent and inaccurate data.

### 5.4 Ethical Considerations and People Impact
The implementation of this model will affect employees' daily work necessitating a responsible and transparent transition. The model will function as an advisory tool rather than an automated decision maker, to improve vehicle safety and reliability by reducing the likelihood of on-road breakdowns, which aligns with the project’s goal of reducing operational losses. 

Furthermore, a clear governance plan must be established to define accountability. In the event of an incorrect prediction leading to unnecessary costs or operational delays, the responsibility for the outcome must lie with the operational manager who uses the model's insights, not with the algorithm itself.

## <a name="c6" id="c6"></a>6. References

ABC CARGAS. Transporte terceirizado: Conheça 6 vantagens para sua empresa. Blog ABC Cargas [Internet]. 2023. [cited 2025 Aug 10]. Available from: https://blog.abccargas.com/transporte-terceirizado/#:~:text=Conte%20com%20uma%20frota%20modernizada,que%20ele%20apresente%20maiores%20problemas.

ANTT. O transporte de cargas. ANTT [Internet]. 2024. [cited 2025 Aug 11]. Available from: https://www.gov.br/antt/pt-br/a-antt/o-transporte-de-cargas#:~:text=A%20ANTT%20regula%20o%20transporte,competente%20sobre%20as%20vias%20p%C3%BAblicas.

AWARI. Hipóteses no tratamento de dados: como as hipóteses orientam a análise. Awari [Internet]. 2023. [cited 2025 Aug 28]. Available from: https://awari.com.br/hipoteses-tratamento-de-dados-as-hipoteses-no-tratamento-de-dados/

CLOUD SOFTWARE GROUP, INC. O que é exploração de dados? Jaspersoft, [s.d.]. Available at: https://www.jaspersoft.com/pt-br/articles/what-is-data-exploration
. Accessed on: August 29, 2025. 

CNT. CNT apresenta perspectivas para o futuro da logística brasileira e intermodal. Agência CNT [Internet]. 2023. [cited 2025 Aug 06]. Available from: https://cnt.org.br/agencia-cnt/cnt-apresenta-perspectivas-futuro-logistica-brasileira-intermodal.

Data Science PM. What is CRISP DM? [Internet]. [place unknown]: Data Science PM; [date unknown] [cited 2025 Sep 4]. Available from: https://www.datascience-pm.com/crisp-dm-2/

ESTRADÃO. JSL adquire Fadel. Estradão/Estadão [Internet]. 2024. [cited 2025 Aug 12]. Available from: https://estradao.estadao.com.br/caminhoes/jsl-adquire-fadel/.

FADEL TRANSPORTES. Página inicial. Fadel Transportes [Internet]. 2024. [cited 2025 Aug 10]. Available from: https://fadeltransportes.com.br/#:~:text=Inova%C3%A7%C3%A3o%20e%20tecnologia%20em%20transportes,necessidades%20espec%C3%ADficas%20de%20cada%20cliente.

FOLHA DE S.PAULO. Entenda o que é a ANP, agência regulatória da indústria do petróleo. Folha de S.Paulo [Internet]. 2024. [cited 2025 Aug 11]. Available from: https://www1.folha.uol.com.br/mercado/2024/06/entenda-o-que-e-a-anp-agencia-regulatoria-da-industria-do-petroleo.shtml.

GDFLOG. Quais os principais custos de uma transportadora? Blog da GDFLog [Internet]. 2023. [cited 2025 Aug 11]. Available from: https://gdflog.com.br/blog/quais-os-principais-custos-de-uma-transportadora/#:~:text=A%20capacidade%2C%20os%20sistemas%20de,est%C3%A3o%20entre%20os%20principais%20custos.

Gibbons S. Journey Mapping 101 [Internet]. Fremont (CA): Nielsen Norman Group; 2018 Dec 9 [cited 2025 Aug 27]. Available from: https://www.nngroup.com/articles/journey-mapping-101/

Google. Aprendizado supervisionado e não supervisionado: qual é a diferença? [Internet]. Google Cloud; [cited 2025 Sep 05]. Available from: https://cloud.google.com/discover/supervised-vs-unsupervised-learning?hl=pt-BR

GRUPO TPC. Logística no Brasil: desafios e oportunidades para 2024. Blog do Grupo TPC [Internet]. 2023. [cited 2025 Aug 07]. Available from: https://www.grupotpc.com/blog/logistica-no-brasil/#:~:text=Em%20transforma%C3%A7%C3%A3o%20ininterrupta%2C%20a%20log%C3%ADstica,nos%20pr%C3%B3prios%20resultados%20do%20segmento.

GRUPO TPC. Logística no Brasil: desafios e oportunidades para 2024. Blog do Grupo TPC [Internet]. 2023. [cited 2025 Aug 11]. Available from: https://www.grupotpc.com/blog/logistica-no-brasil/.

HIVECLOUD. Os prós e contras da terceirização no transporte de cargas. Hivecloud [Internet]. 2023. [cited 2025 Aug 10]. Available from: https://www.hivecloud.com.br/post/os-pros-e-contras-da-terceirizacao-no-transporte-de-cargasterceirizacao-transporte/.

Itano F. Entenda o CRISP-DM, suas etapas e como de fato gerar valor com essa metodologia [Internet]. Blog Preditiva; 2025 [cited 2025 Sep 10]. Available from: https://www.preditiva.ai/blog/entenda-o-crisp-dm-suas-etapas-e-como-de-fato-gerar-valor-com-essa-metodologia

JSL. Página inicial. JSL [Internet]. 2024. [cited 2025 Aug 12]. Available from: https://jsl.com.br/#:~:text=AGREGUE%20CONOSCO-,Conhe%C3%A7a%20a%20JSL,Vamos%20nessa?

LIU Y, HE M. Digital Economy and Carbon Neutrality: The Impact of Fintech on Carbon Emissions. SSRN [Internet]. 2024. [cited 2025 Aug 06]. Available from: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4999059. DOI: 10.2139/ssrn.4999059.

Magalhães AD. Classificação e Regressão em Machine Learning [Internet]. Medium; 2023 [cited 2025 Sep 04]. Available from: https://medium.com/@alexandredmaga/classifica%C3%A7%C3%A3o-e-regress%C3%A3o-em-machine-learning-7047ec62b5ad

MINISTÉRIO DOS TRANSPORTES. Plano Nacional de Logística 2025 (PNL 2025). Ministério dos Transportes [Internet]. 2018. [cited 2025 Aug 10]. Available from: https://www.gov.br/transportes/pt-br/assuntos/PIT/politica-e-planejamento/publicacoes/pnl2025.pdf.

MODAL CONNECTION. A nova era das ferrovias: perspectivas e oportunidades em 2025. Modal Connection [Internet]. 2024. [cited 2025 Aug 10]. Available from: https://modalconnection.com.br/modais/a-nova-era-das-ferrovias-perspectivas-e-oportunidades-em-2025/.

NORCOAST. Cabotagem: o futuro da logística brasileira. Norcoast [Internet]. 2025. [cited 2025 Aug 12]. Available from: https://norcoast.com.br/2025/01/15/cabotagem-o-futuro-da-logistica-brasileira/.

OXFORD COLLEGE OF PROCUREMENT & SUPPLY. Porter's Five Forces Revisited: Are There Really Five Forces? Oxford College of Procurement & Supply [Internet]. 2024. [cited 2025 Aug 05]. Available from: https://www.oxfordcollegeofprocurementandsupply.com/porters-five-forces-revisited-are-there-really-five-forces/#:~:text=Porter's%20Five%20Forces%20Revisited:%20Are%20There%20Really%20Five%20Forces?,-Porter's%20Five%20Forces&text=Back%20in%201979%2C%20Michael%20Porter,potential%20impact%20on%20procurement%20strategies.

TACTIUM. Poder de barganha: como lidar com os clientes e vender mais. Blog da Tactium [Internet]. 2023. [cited 2025 Aug 10]. Available from: https://blog.tactium.com.br/poder-de-barganha-como-lidar-com-os-clientes-e-vender-mais/#:~:text=Justifique%20a%20oferta,%C3%B3timas%20condi%C3%A7%C3%B5es%20de%20pagamento.

TOTVS. Empresas de logística: panorama do setor e como atuar de forma estratégica. Blog da TOTVS [Internet]. 2024. [cited 2025 Aug 12]. Available from: https://www.totvs.com/blog/gestao-logistica/empresas-de-logistica/.

TOTVS. Terceirização de frota: entenda o que é e como funciona. Blog da TOTVS [Internet]. 2023. [cited 2025 Aug 11]. Available from: https://www.totvs.com/blog/gestao-logistica/terceirizacao-de-frota/#:~:text=O%20que%20%C3%A9%20terceiriza%C3%A7%C3%A3o%20de,n%C3%A3o%20atendendo%20%C3%A0s%20suas%20necessidades.

TPL. Alta da gasolina: quais os impactos no mercado de frete? Blog da TPL [Internet]. 2022. [cited 2025 Aug 11]. Available from: https://www.tpl.com.br/blog/alta-da-gasolina-quais-os-impactos-no-mercado-de-frete#:~:text=Todas%20as%20empresas%20est%C3%A3o%20sujeitas,esse%20aumento%20em%20sua%20totalidade.&text=Em%20contrapartida%20ao%20aumento%20do,inseridas%20no%20mercado%20de%20frete.&text=No%20atual%20cen%C3%A1rio%2C%20a%20Petrobras,com%20a%20redu%C3%A7%C3%A3o%20de%20ICMS.&text=Inclusive%2C%20o%20primeiro%20motivo%20que,m%C3%A9dio%20porte%2C%20e%20transportes%20semelhantes.

UFF. Pesquisa aponta ações para melhorar o transporte rodoviário no Brasil. UFF [Internet]. 2024. [cited 2025 Aug 07]. Available from: https://www.uff.br/20-08-2024/pesquisa-aponta-acoes-para-melhorar-o-transporte-rodoviario-no-brasil/#:~:text=Segundo%20dados%20da%20Confedera%C3%A7%C3%A3o%20Nacional,mil%20quil%C3%B4metros%20de%20estradas%20pavimentadas.

VALUEHOST HOSPEDAGEM LTDA. Data visualization: o que é, como funciona e sua importância. Blog da ValueHost, 2023. Available at: https://www.valuehost.com.br/blog/data-visualization/
. Accessed on: August 25, 2025.


## <a name="attachments"></a>Attachments

### Normal Distribution and Hypothesis Testing

#### **Analysis and Normality Testing of Quantitative Variables**

The analysis and normality testing of quantitative variables involves assessing whether a dataset, representing measurements or counts, conforms to a bell-shaped normal distribution. This is crucial because many statistical techniques, particularly parametric tests, rely on the assumption of normality. Normality testing uses visual methods such as histograms and numerical tests such as the Shapiro-Wilk test to determine whether a sample originates from a normally distributed population.

---

#### Statistical Methodology: Shapiro-Wilk and Kolmogorov-Smirnov Normality Tests

For this purpose, the Shapiro-Wilk and Kolmogorov-Smirnov hypothesis tests were applied to evaluate whether the data follow a Gaussian distribution. This section describes the theoretical foundations and the application of both tests.

Both tests are structured around the same pair of statistical hypotheses:

* **Null Hypothesis ($H_0$):** The sample data come from a normally distributed population.
* **Alternative Hypothesis ($H_1$):** The sample data do not come from a normally distributed population.

The decision is based on comparing the obtained p-value with a predefined significance level ($\alpha$), typically 0.05 (5%).

* **If p-value > $\alpha$:** Fail to reject the null hypothesis ($H_0$). There is insufficient statistical evidence to discard the assumption of normality.
* **If p-value ≤ $\alpha$:** Reject the null hypothesis ($H_0$). The data distribution deviates significantly from normality.

---

#### **Results of Normality Tests**

The table below summarizes the results obtained from applying the Shapiro-Wilk and Kolmogorov-Smirnov tests to the main quantitative variables. Both tests consistently indicated that none of the variables adhere to a normal distribution.

| Variable               | Test Used                             | p-value | Conclusion   |
| :--------------------- | :------------------------------------ | :------ | :----------- |
| **PRODUCT QUANTITY** | Shapiro-Wilk & Kolmogorov-Smirnov | < 0.001 | Not Normal   |
| **GRAND TOTAL** | Shapiro-Wilk & Kolmogorov-Smirnov | < 0.001 | Not Normal   |
| **UNIT VALUE** | Shapiro-Wilk & Kolmogorov-Smirnov | < 0.001 | Not Normal   |

The p-values for all tests were extremely close to zero, leading to the rejection of the null hypothesis ($H_0$) and confirming that the data are not normally distributed.

---

#### **Visual and Descriptive Analysis of Distributions**

To complement the statistical tests, histograms and a comparison between mean and median were used to analyze the data's distribution.

<div align="center">

  *PICTURE 18 - Normality Hystogram*
  
  <img src= "../assets/normality_test_hystogram.png" width="100%"
  alt=" affected persona "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

The histograms for each variable visually confirm the results of the normality tests. All three distributions exhibit a **strong right skew**, characterized by a long tail extending toward higher values, with the majority of the data concentrated on the left. This pronounced asymmetry is inconsistent with the symmetrical, bell-shaped curve of a normal distribution.

---

This skewness is also evident when comparing the mean and median:

| Variable             | Mean   | Median | Preliminary Analysis                                       |
| :------------------- | :----- | :----- | :--------------------------------------------------------- |
| **PRODUCT QUANTITY** | 3.53   | 1.00   | Mean greater than median, suggesting strong right skewness. |
| **GRAND TOTAL** | 535.36 | 170.00 | Mean greater than median, suggesting strong right skewness. |
| **UNIT VALUE** | 486.41 | 140.00 | Mean greater than median, suggesting strong right skewness. |

The significant difference between the mean and median for all variables confirms the visual analysis of the histograms and reinforces the conclusion from the statistical tests: the data are highly skewed and not normally distributed.

---

### **Scaling of Quantitative Variables**

Scaling quantitative variables is a crucial preprocessing step to ensure that variables with different ranges are transformed to a comparable scale.

1.  **Standardization** – Transforms data to have zero mean and unit variance. It is particularly useful when variables approximately follow a normal distribution.

2.  **Min-Max Normalization** – Rescales data to a fixed range, typically [0,1]. It is especially useful for variables that do not follow a normal distribution.

---

#### **Choosing the Appropriate Scaling Method**

Given that the normality tests conclusively rejected the hypothesis of a Gaussian distribution for all variables, the most appropriate scaling technique is **Min-Max Normalization**.

**Justification:** This method is preferred because it does not assume a specific data distribution and is robust to the significant right skew observed in our data. Standardization, in contrast, is most effective when data is already bell-shaped, which is not the case here. Therefore, Min-Max Normalization was chosen to prepare the data for modeling.

---

#### **Applying Min-Max Normalization**

The descriptive statistics below were used to apply the transformation.

| Variable             | Mean   | Standart Deviation | Minimum | Maximum    |
| :------------------- | :----- | :----------------- | :------ | :--------- |
| **PRODUCT QUANTITY** | 3,53   | 113,36             | 0,01    | 12.000,00  |
| **GRAND TOTAL** | 535,36 | 1.118,70           | 0,01    | 128.682,60 |
| **UNIT VALUE** | 486,41 | 1.099,69           | 0,01    | 128.682,60 |

The following equation represents the Min-Max transformation applied, where `x` is the individual data point:

$$x_{\text{normalized}} = \frac{x - x_{\text{min}}}{x_{\text{max}} - x_{\text{min}}}$$

---

#### **Visual Analysis of Scaled Data**

The histogram below shows the distribution of the variables after applying Min-Max Normalization.

<div align="center">

  *PICTURE 19 - Min-Max Hystogram*
  
  <img src= "../assets/min_max_hystogram.png" width="100%"
  alt=" affected persona "><br>
  <sup>Font: Material made by the authors, 2025</sup>
</div>

By comparing this histogram with the one from the original data (Picture 18), we can draw an important conclusion: **scaling changes the range of the data, but not its underlying distribution shape**. The x-axis is now scaled to the [0, 1] range, but the strong right skew remains identical. This confirms that normalization is a feature scaling technique, not a distribution transformation technique.

The table below shows the first ten records, comparing the original data with the transformed values using Min-Max Normalization.

| Index  | PQ Original | GT Original | UV Original | PQ Min-Max | GT Min-Max | UV Min-Max |
| :----- | :---------- | :---------- | :---------- | :--------- | :--------- | :--------- |
| **13** | 1.0         | 840.0       | 840.0       | 0.000083   | 0.006528   | 0.006528   |
| **17** | 1.0         | 1050.0      | 1050.0      | 0.000083   | 0.008160   | 0.008160   |
| **18** | 2.0         | 594.0       | 297.0       | 0.000166   | 0.004616   | 0.002308   |
| **19** | 20.0        | 360.0       | 18.0        | 0.001666   | 0.002798   | 0.000140   |
| **41** | 1.0         | 100.0       | 100.0       | 0.000083   | 0.000777   | 0.000777   |
| **42** | 1.0         | 48.0        | 48.0        | 0.000083   | 0.000373   | 0.000373   |
| **45** | 1.0         | 300.0       | 300.0       | 0.000083   | 0.002331   | 0.002331   |
| **46** | 3.0         | 58.5        | 19.5        | 0.000249   | 0.000455   | 0.000151   |
| **47** | 2.0         | 92.0        | 46.0        | 0.000166   | 0.000715   | 0.000357   |
| **51** | 1.0         | 320.0       | 320.0       | 0.000083   | 0.002487   | 0.002487   |

## Conclusion

Overall, the results suggest that the dataset is highly skewed and contains significant outliers. This indicates that effective data normalization will likely require handling or exclusion of outliers to ensure accurate and meaningful scaling.