import pandas as pd 
import numpy as np 
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

def main():
    dataset = pd.read_csv("iris.csv")
    X = dataset.iloc[:, [0,1,2,3]].values
    print(X.shape)
    
    model= KMeans(n_clusters = 3, init= 'k-means++', n_init = 10, random_state =42)
    y_kmeans = model.fit_predict(X)
    
    print("value of y_kmeans")
    print(y_Kmeans.shape)
    
    print("Cluster of Setosa : 0")
    for i in range(10):
        print(X[i], y_kmeans[i])
        
    print("Cluster of Versicolor : 1")
    for i in range(51,61):
        print(X[i], y_kmeans[i])
        
    print("Cluster of Verginica : 2")
    for i in range(101,111):
        print(X[i], y_kmeans[i])
    
    
 
   
    
if __name__ == "__main__":
    main()