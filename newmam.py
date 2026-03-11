import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Conv1D, GlobalMaxPooling1D, Dense

#for evaluating matrics
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, confusion_matrix, classification_report
)
import matplotlib.pyplot as plt

x=np.array([[[3],[3],[3],[3],[3]],[[2],[2],[2],[2],[2]],[[7],[7],[7],[7],[7]],[[8],[8],[8],[8],[8]]],dtype="float32")
#Lables:1=efficient(low emmitsion/low usage), 0=inefficient(high emmitsion/high usage)
y=np.array([1,1,0,0],dtype="int32")

#split data into training and testing sets
#with tiny data, result vary a lot, this is just to demostrate the step of splitting data, in real world you should have more data to train and test your model 
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.5,random_state=42)

print("train samples:", len(x_train), "test samples:", len(x_test))

#Build a simple 1D CNN model
model=Sequential([
    Input(shape=(7,1)),
    Conv1D(4,3, activation="relu"),
    GlobalMaxPooling1D(),
    Dense(1, activation="sigmoid")
])

#compile with accuracy metric
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])

#train the model
history=model.fit(x_train,y_train, epochs=50, verbose=0)
print("training complete")

#step 1: predict probabilities on test data
y_prob= model.predict(x_test,verbose=0).ravel()
print("predicted probabilities:", y_prob)

#step 2: convert probabilities to class labels using a threshold of 0.5
y_pred= (y_prob >= 0.5).astype(int)
print("predicted class labels:", y_pred)
print("true class labels:", y_test)

#step 3: accuracy
accuracy= accuracy_score(y_test, y_pred)
print("accuracy:", accuracy)

#step 4: confusion matrix
conf_matrix= confusion_matrix(y_test, y_pred)
print("confusion matrix:")
print(conf_matrix)

#step 5: classification report
print("classification report:")
print(classification_report(y_test, y_pred, target_names=["inefficient(0)", "efficient(1)"]))