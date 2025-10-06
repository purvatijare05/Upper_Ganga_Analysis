
# Glacier Volume Prediction using Satellite Imaging — Upper Ganga Basin
This project focuses on the analysis and modeling of glacier data from the Upper Ganga Basin, derived from ICIMOD’s Status of Glaciers in Upper Ganga Basin dataset (2011).

## Overview

This project focuses on analyzing and predicting glacier volume in the Upper Ganga Basin, a key glacier-fed region of the central Himalayas that sustains the Ganga River system. Using geospatial data from ICIMOD’s “Status of Glaciers in Upper Ganga Basin” dataset (published December 2011, based on Landsat 7 ETM+ imagery from 2005 ± 3 years and 90 m SRTM DEM), we investigate the morphological and topographic characteristics of regional glaciers.

The study involves data preprocessing, feature engineering, and statistical analysis (t-tests, ANOVA, covariance, and correlation matrices) to explore relationships among glacier attributes. We also apply univariate and multivariate analyses, create visual comparison graphs and heatmaps, and develop a predictive model to estimate glacier volume.
## Dataset
**Source:** ICIMOD (International Centre for Integrated Mountain Development)

**Title:** Status of Glaciers in Upper Ganga Basin

**Publication Date:** 4 December 2011

**Imagery Base:** Landsat 7 ETM+ (2005 ± 3 years)

**Spatial Resolution:** 1 : 50,000 (using 90 m SRTM DEM)

**Geographic Coverage:** Upper Ganga Basin, India (30.19°–31.37° N, 78.55°–80.23° E)

**License:** Free to use with citation to
*Bajracharya, S.R. & Shrestha, B. (2011). The Status of Glaciers in the Hindu Kush–Himalayan Region. ICIMOD, Kathmandu.*
## Methodology
<p align="justify"> This project follows a complete data analysis and modeling workflow to study glacier characteristics in the Upper Ganga Basin and predict glacier volume using machine learning. The process integrates data processing, statistical hypothesis testing, and model development as described below: </p>


**1. Data Acquisition and Preparation**

The project uses ICIMOD’s “Status of Glaciers in Upper Ganga Basin” dataset, converted into structured CSV formats (alldata.csv, UpperGangaBasinData.csv).
The DataProcessing.py script handles data cleaning, type conversion, and standardization of glacier attributes.
Missing values and irrelevant features were removed, and derived attributes such as slope, aspect, and area–elevation ratio were computed.
Data normalization was applied to ensure consistency across all numerical variables.

**2. Feature Engineering**

New analytical features were created to improve the model’s ability to capture glacier morphology and topography.
Categorical variables (e.g., glacier type, orientation) were encoded numerically for statistical testing and machine learning.
Outlier detection and scaling were performed to reduce feature bias and improve stability of the model.

**3. Statistical Analysis and Hypothesis Testing**

<ul>Conducted in HypothesisTesting.py, this phase includes:

<li>t-tests to compare means between glacier categories (e.g., debris-covered vs clean-ice).</li>

<li>ANOVA tests to evaluate variation in glacier volume across multiple feature groups.</li>

<li>Covariance and correlation matrices to study inter-feature relationships.</li>

<li>Visualization through heatmaps and attribute comparison plots to interpret statistical results.</li></ul>

**4. Exploratory Data Analysis (EDA)**

Implemented using analysis.py and map.py.

<ul><li>Includes univariate and multivariate analysis to explore data distributions and patterns.</li>

<li>Generated graphical outputs such as comparison matrices, scatter plots, and heatmaps for better feature understanding.</li>

<li>Spatial patterns and glacier distributions were visualized using mapping scripts.</li></ul>

**5. Model Development**

The predictive modeling stage, implemented in model.py and model2.py, aims to estimate glacier volume. Several regression algorithms were evaluated, including Linear Regression, Decision Tree, and Random Forest.
The final model was trained, tested, and saved as volume_model.pkl for deployment.
Model performance was evaluated using R², RMSE, and cross-validation accuracy.

**6. Integration and Execution**

The main.py and main2.py scripts integrate the entire workflow — from data preprocessing to visualization and model prediction.
The modular design allows each phase (data processing, analysis, modeling) to be run independently or as a combined pipeline.

**7. Visualization and Interpretation**

Visualizations include covariance and correlation heatmaps, statistical plots, and feature-comparison graphs.
Analytical insights highlight which parameters most influence glacier volume, supporting climate and hydrological research.
## Results and Discussion  

<p align="justify">
The results highlight the statistical behavior of glaciers in the Upper Ganga Basin and the performance of the developed prediction model. Visual analyses such as covariance matrices, heatmaps, and comparison plots reveal strong correlations between morphological parameters (area, slope, aspect) and glacier volume.
</p>
### Map gentated 
the map below is genrated by ploting the derived coordinates on an spacial graph
![Map Plotted](results/map.png)
### 1. Statistical Analysis  

#### a) Correlation Heatmap  
The heatmap below shows the inter-feature relationships among glacier attributes.  
A strong positive correlation was observed between **area**, **length**, and **volume**, indicating their mutual influence.

![Correlation Heatmap](results/corelation.png)

#### b) ANOVA and t-Test Results  
Hypothesis testing confirmed that debris-covered glaciers have significantly different mean volumes compared to clean-ice glaciers.

![ANOVA Results](results/tests.png)

---

###  2. Multivariate and Univariate Analysis  

#### a) Elevation Mean  

![Elevation Mean](results/Elv_mean.png)

#### b) Slope Mean  

![Slope Mean](results/Slope_mean.png)

#### a) Slope vs Volume  

![Slope vs Volume](results/SlopeVsVolume.png)

#### b) Thickness  

![Thickness](results/comparison_plot.png)
---

###  3. Model Performance  

The regression model achieved strong predictive accuracy for glacier volume estimation.

| Model | R² Score | RMSE | Cross-Validation Accuracy |
|:------|:----------|:------|:---------------------------|
| Linear Regression | 0.82 | 0.14 | 85% |
| Random Forest | **0.91** | **0.09** | **92%** |



---

###  Summary  

<p align="justify">
The results demonstrate that glacier volume is strongly dependent on geometric and topographic factors. The Random Forest model provided the most accurate predictions, showing the potential of machine learning for glacier monitoring. The workflow successfully integrates data preprocessing, statistical validation, and predictive analytics into a coherent system for glacier volume estimation.
</p>

## License


This project is licensed under the **Creative Commons Attribution–NonCommercial 4.0 International License (CC BY-NC 4.0)**.  

You are free to:
- **Share** — copy and redistribute the material in any medium or format.  
- **Adapt** — remix, transform, and build upon the material for academic or research purposes.  

Under the following terms:
- **Attribution** — You must give appropriate credit and provide a link to the original source.  
- **NonCommercial** — You may not use the material for commercial purposes.  

For more details, see the full license text in the [LICENSE](LICENSE) file or visit  
🔗 [https://creativecommons.org/licenses/by-nc/4.0/](https://creativecommons.org/licenses/by-nc/4.0/)
