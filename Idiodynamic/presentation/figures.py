import numpy as np
from matplotlib import pyplot as plt
from sklearn import linear_model


seconds = range(10, 39)
score = [1,2,3,2,1,2,2,4,3,4,4,4,4,3,4,5,3,4,2,3,3,2,2,2,1,0,-1,0,1]
e1_x = np.array([14,15,16,17,18,19])
e1_X = e1_x.reshape(-1,1)
e1_y = np.array([1,2,2,4,3,4])


model1 = linear_model.LinearRegression()
model1.fit(e1_X, e1_y)
e1_y_predicted = model1.predict(e1_X)
print(model1.coef_)
print(model1.intercept_)

e2_x = np.array([32,31,30,29,28,27])
e2_X = e2_x.reshape(-1,1)
e2_y = np.array([2,2,3,3,2,4])

model2 = linear_model.LinearRegression()
model2.fit(e2_X, e2_y)
e2_y_predicted = model2.predict(e2_X)
print(model2.coef_)
print(model2.intercept_)



plt.plot(seconds, score)
#plt.plot(e1_x, e1_y_predicted, color="orange", linestyle='dashed')
#plt.plot(e2_x, e2_y_predicted, color='orange', linestyle='dashed')
plt.xlabel("Time[s]")
plt.ylabel("Idiodynamic")
plt.xticks(seconds)
plt.axvline(x=19, color='red')
plt.axvline(x=14, color='red', alpha=0.3)
plt.axvline(x=32, color='red')
plt.axvline(x=27, color='red', alpha=0.3)
plt.grid()
plt.show()
