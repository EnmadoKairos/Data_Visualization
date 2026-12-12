# t-SNE and UMAP

Source: 10-tsne_umap (1).pdf, pp. 1–48 (supplied lecture PDF; paraphrased notes).

t-SNE constructs high-dimensional neighbor probabilities with bandwidth related to perplexity, uses a heavy-tailed Student distribution in the low-dimensional map to address crowding, and optimizes a divergence between similarities. Initialization, perplexity and runtime affect results. UMAP approximates local manifold structure, builds fuzzy neighborhood relations and optimizes a low-dimensional representation. Its parameters, including number of neighbors and minimum distance, influence the map. The slides compare both algorithms and illustrate them on MNIST. References: van der Maaten & Hinton (2008), McInnes et al. (2018), UMAP documentation.
Project implication: an embedding is not a physical orbit map. If used, report parameters, seeds, scaling, sensitivity and interpretation limits; avoid reading cluster sizes or intercluster distances as direct physical risk.
