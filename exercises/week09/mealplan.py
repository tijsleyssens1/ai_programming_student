import numpy as np
import osqp
from scipy.sparse import csc_matrix

def maaltijd_matrices(nutriënten, doelen):
    N = np.asarray(nutriënten, dtype=float)
    t = np.asarray(doelen, dtype=float).ravel()

    P_dense = 2.0 * (N.T @ N)
    q = -2.0 * (N.T @ t)

    P = csc_matrix(P_dense)
    return P, q