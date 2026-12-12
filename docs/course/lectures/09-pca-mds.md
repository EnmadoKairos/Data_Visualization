# PCA and MDS

Source: 9-pca_mds(1).pdf, pp. 1–31 (supplied lecture PDF; paraphrased notes).

PCA is introduced via vector spaces and basis changes. It finds orthogonal directions maximizing projected variance sequentially; explained variance helps decide the retained dimensionality. The reduced representation is a linear projection, and a high explained variance does not guarantee preservation of all local structures. MDS seeks a low-dimensional configuration reflecting pairwise similarities/dissimilarities. Classical MDS uses distance-matrix centering and eigendecomposition; exact representation is generally not possible when dimensions are reduced. The lecture illustrates both with examples including MNIST.
Project implication: only use these if multivariate orbital features answer a justified question. Document preprocessing, metric, variance or distance preservation and limitations. Do not interpret projection axes as physical orbit coordinates unless justified.
