import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
import statsmodels.formula.api as smf

#Instead of using scipy i have used the statsmodel.formula.api because it is more specific
#and efficient for statistical analysis

url =  "https://raw.githubusercontent.com/selva86/datasets/master/Auto.csv"
df = pd.read_csv(url)

#Task 1
print("~~~~~~~~TASK 1~~~~~~~~")
#Making the matrix descriptive statistics for all values (numeric)
#where df_reg remove the name column from the regression
#using set_option to show all the columns
pd.set_option('display.max_columns', None)
df_reg= df.drop("name", axis=1)
print(df_reg.describe())

#creating scatterplot matrix with seaborn creating statistical data visualization
sns.pairplot(df_reg)

#creating correlation matrix
#using set_option to show all the columns
pd.set_option("display.max_columns", None)
corr_matrix = df_reg.corr()
print(corr_matrix)

#Task 2
print("~~~~~~~~TASK 2~~~~~~~~")
#First we need to define the dependent and independent variables
#Then we need to have a constant for the intercept
#And last we fit the regression model and print it out
Y = df_reg["mpg"]
X = df_reg.drop("mpg", axis=1)
X = sm.add_constant(X)
model = sm.OLS(Y, X).fit()
print(model.summary())

#Task 3
#Residuals vs fitted plot and clarifying with x label and y label
#using lowess to draw a smoothing line on the plot to see if there are any patterns
plt.figure(figsize=(12,8))
sns.residplot(x=model.fittedvalues, y=model.resid, lowess=True, color='red')
plt.xlabel("Fitted values")
plt.ylabel("Residuals")
plt.show()

#QQ-plot residuals checking if the residuals from the regression are normally distributed
fig = plt.subplots(figsize=(12,8))
sm.qqplot(model.resid)
plt.title("QQ-plot of residuals")
plt.show()

#histogram residuals and clarifying with x label
#using kde to see if the residuals are normally distributed
plt.figure(figsize=(12,8))
sns.histplot(model.resid, kde=True)
plt.xlabel("Residuals")
plt.show()

#Leverage vs cooks distance plot with a 1x1 grid of subplots
fig_influence =plt.figure(figsize=(12,8))
fig_influence = sm.graphics.influence_plot(model, ax=fig_influence.add_subplot(111))
plt.title("Leverage vs Cooks distance")
plt.show()

#Task 4
print("~~~~~~~~TASK 4~~~~~~~~")
#First we need to add an interaction term and then fit the new model with our new interaction term, then we print the summary
formula_interact = "mpg ~ cylinders + displacement + horsepower + weight + acceleration + year + origin + horsepower:weight"
model_interact = smf.ols(formula=formula_interact, data=df).fit()
print(model_interact.summary())

#Task 5
print("~~~~~~~~TASK 5~~~~~~~~")
#Adding transformations to all variables
#Then fit the model with the new transformed variables
#creating a dummy variable for origin since it is categorical
print("Transformations")
df["log_weight"] = np.log(df["weight"])
df["sqrt_horsepower"] = np.sqrt(df["horsepower"])
df["displacement_sq"] = df["displacement"]**2
df["log_cylinders"] = np.log(df["cylinders"])
df["sqrt_acceleration"] = np.sqrt(df["acceleration"])
df["year_sq"] = df["year"]**2


transformed_formula = "mpg ~ log_cylinders + displacement_sq + sqrt_horsepower + log_weight + sqrt_acceleration + year_sq + C(origin)"
transformed_model = smf.ols(formula=transformed_formula, data=df).fit()
print(transformed_model.summary())


