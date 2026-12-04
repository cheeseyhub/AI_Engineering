"""
The data set that I am going to train on can be found over here.:
https://www.kaggle.com/datasets/zubairmustafa/spam-and-ham-classification-balanced-dataset

"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer


data = pd.read_csv("spam_and_ham_classification.csv")
labels = data["label"]
text = data["text"];


x_train, x_test,y_train, y_test = train_test_split(text,labels,test_size=0.25,random_state=42)


vectorizer = CountVectorizer();
bag_of_words_train = vectorizer.fit_transform(x_train);
bag_of_words_test = vectorizer.transform(x_test);


model = MultinomialNB();
model.fit(bag_of_words_train,y_train);


user_input = input("Enter the email : ");
user_input_vectorize = vectorizer.transform([user_input]);

prediction = model.predict(user_input_vectorize);
print(prediction);

# predictions = model.predict(bag_of_words_test);
# print(predictions)






