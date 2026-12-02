"""
The data set that I am going to train on can be found over here.:
https://www.kaggle.com/datasets/zubairmustafa/spam-and-ham-classification-balanced-dataset

"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB


data = pd.read_csv("spam_and_ham_classification.csv")
labels = data["label"]
text = data["text"];


x_train, x_test,y_train, y_test = train_test_split(text,labels,test_size=0.25,random_state=42)




