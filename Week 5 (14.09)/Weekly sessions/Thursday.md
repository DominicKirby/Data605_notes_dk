

#### Data Cleaning methods
**Data types**
- Check if all data types are correct and consistent.
**Null values**
- Check for any null values or empty values.
**Duplicates**
- Check for any duplicate rows.
**Validation of data points**
- If any calculation is done checking they are correct.

#### Visualisation libraries
**Seaborn and MatPlotLib**
- https://seaborn.pydata.org/
- https://matplotlib.org/

**Seaborn**
- Has in built datasets that can be read into a pandas DataFrame
- Easier to use as all information is built into small formulas
- Bar plot automatically does mean value
- Built on top of seaborn

**MatPlotLib**
- Basic, mathematical, not fancy and no additional features in built without stating
- Forces manual dictation and data preparation before using it


#### Afternoon task
**Machine learning**

**Preparation and lifecycles of the 3 main types of machine learning**
- 

**Linear/ Logistic (Supervised) and k means clustering (Unsupervised)**
- Assumptions made
- Python example of each 
- How it works and what it does
- Type of ML
- (Optional add in about validation and performance metrics)

**Examples** 
- Linear regression : tips prediction from total bill
- Logistic regression : likelihood of survival on the titanic
- K-means Clustering - Iris dataset - unsupervised model and create clusters of specific species

**Aim for 20 mins**
- 5 min intro
- 5 min per algorithm



# Reinforced Machine Learning

  

Process in which the autonomous agents learns to make decisions on its own based on interactions it has with the environment. This method works by giving rewards based on certain desirable actions that are completed (very similar to training a dog with treats).

  
  

## Components

  

**Policy** : The set of actions that the agent can take in any one moment, for example an autonomous car can accelerate, decelerate and turn either way.

  

**Reward Signal** : The actual feedback that is given back to the agent following an action, the sole goal of the agent is to maximise this value, for example for a car the reward signal would be time saved over a benchmark lap.

  

**Value Function** : The created function that predicts the future given the agent takes a certain action or being in a given state, for example the agent would give weight to driving forward as the future state could be a higher reward than the given state.

  

**Model** : This is an optional further component and is used by the agent to predict the reward of certain actions and can dictate the next choice of the agent, for example the model may dictate the going forward would grant higher reward than dirving backwards for this autonomous car.

  

## Preparation

  

The largest part of preparation is selecting the set up you would like to use,

this includes the agent, environment, initial state of the agent, the set of possible actions and and the rewards for each action in each case. The rest of the method includes letting the agent figure out how to maximise reward based on taking each action at which state.

  
  

## Lifecycle

The main lifecycle of reinforcement learning is the inputting of raw data, the investigative phase, and the outputted data, with the investigative phase taking one of two structures, the first offline where all actions are taken then sent off and a reward and state for the result of the actions taken, and online where there is a direct cycle of action then state and reward simultaneously then further action until the task is completed.

  

## Main Applications of this

  

**Robotics** : In robotics the main aim is for the robot to successfully complete its task in any situation so by using a reward based encouragement method means that irrespective of the area the robot places more weight on doing such actions in each state. For example, for a robot that walks, the robot will always try to walk if you set it at a certain state so in any situation it will try and achieve that or place more weight on it at least.

  

**Chatbots** : From investigations into the effectiveness of training chatbots in different ways, it was found that reinforcement learning granted the best results over supervised and unsupervised methods. This is likely because the agent gets an idea of what a "good" idea looks like, which may be well-reasoned or legible for example, and then will always aim to provide an answer of such format. So, the result is the weight placed on preffered answers means irrespective of situation the agent will provide the "good" answers.

  

## Limitations

  

The biggest limitation is time and data taken in order to be trained to an high-level, as the majority of reinforced machine learning methods is incorrect inputs and the agent not knowing the best action in a state.

  

Absurd shortcuts and ways to maximise reward in unforeseen ways is common too. For example, cutting through a park to drive round a corner. So, time can be wasted solving unecessary issues faced.


# **Logistic Regression**

  

Logistic regression is a supervised method of classifying inputs into categories, the three main types of logistic regression are as follows: binomial, multinomial, and ordinal. With binomial used for classifying an input into 2 categories, multinomial into more then 2 categories, and ordinal for ordered classes for example low, medium, and high. Binomial is by far the most common used and is the one we will look at here in this section.

  

Binomial Logistic regression is used to predict the probability of an input belonging to one of 2 disctinct categories, i.e. 0 or 1, Yes or No, True or False.

  

## **Key Assumptions**

1. **Independent observations** - all observations should be independent of one another.

2. **Binary Dependent Variable** - the target should always be 2 choices.

3. **Linearity of Log-Odds** - The relationship between the independent variables and the dependent variable should have a linear relationship to the log odds - ln($\frac{p}{1 - p}$).

4. **No Extreme Outliers** - No pieces of data well outside the mean of the data.

5. **Large Sample Size** - Encourages more stable predictions.

  
  

## **How it works**

  

This method works by using mathematical functions to shrink data of any size down into probabilities, the main two formulas used are the **transformation function** of the data and the **sigmoid function**.

  

### **Transformation function**

$ Z = w \cdot X + b$

  

Z is the outputted transformed data and X is the inputted data, and w and b are learnt across the lifecycle of the model, and are tested against the supervised data to give a represenation of how "good" the model is.

  

### **Sigmoid function**

  

$\sigma (z) = \frac{1}{1+e^{-z}} $

  

This is the normalisation of the transformed data and what places the values on the pre-defined sigmoid S-curve, which is then a probability that it lies on the either category as were defined earlier.

  

## **Validation and performance metrics**

  

The four main metric used are:

1. Accuracy - Correctly classified instances percentages in total.

2. Precision - Percentage of positive classifications that were correct actually positive.

3. Recall - Percentage actual positives that are classified correctly.

4. F1 Score - Harmonic mean of precision and recall ($2 * \frac{Precision * Recall}{Precision + Recall}$)


import numpy as np

import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns

from sklearn.model_selection import train_test_split

from sklearn import datasets, linear_model, metrics

  

---------------------------
Code
----------------------------------
# Importing the dataset

titanic = sns.load_dataset('titanic')

  
  

# Cleaning the data as there were only 200 non-null entries in deck out of 900 so not worth keeping

titanic = titanic.drop(columns = 'deck')

titanic = titanic.dropna()

  

# Key information about remaining data post cleaning

titanic.info()
# Logistic model

model = linear_model.LogisticRegression()

  

# Features we account for

X = titanic'age', 'fare', 'pclass', 'adult_male', 'sibsp'

y = titanic['survived']

  

# Setting up training and testing data

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

  

# Fitting the model to the training

model.fit(X_train, y_train)

  

# Predicting the new data from the 20% testing data

y_pred = model.predict(X_test)

  

# Success rate of the model

print(f'Accuracy: {metrics.accuracy_score(y_test, y_pred):.5f}')

  

# Printing the weight of the models

for feature, coef in zip(X.columns, model.coef_[0]):

  print(f"{feature}: {coef:.4f}")
  

# Test Passenger

new_passenger = pd.DataFrame(

    {

        'age': [25],

        'fare': [71.2833],

        'pclass': [1],

        'adult_male': [False],  

        'sibsp': [1],

    }

)

  

# Predicting the survival of this artificial passenger

predict = model.predict(new_passenger)

predict_prob = model.predict_proba(new_passenger)

  

# Prediction and probability of survival

if predict[0] == 1:

  print(f"The model believes this passenger will survive with {100 * predict_prob[0][1]:.3f}% probability of survival.")

else:

  print(f"The model believes this passenger will not survive with {100 * predict_prob[0][1]:.3f}% probability of survival.")