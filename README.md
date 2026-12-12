# Noise2Self

Can a neural network learn to remove noise using only noisy images?

The network predicts hidden pixels from their neighbors. With independent noise, neighboring pixels help predict the image but reveal little about the noise at the hidden pixel. When noise is spatially correlated, the network can learn to reproduce it.

[Open the executed notebook](Noise2Self.ipynb)

![Denoising the same camera image under independent and correlated noise](results/comparison.png)

The two rows have the same expected noise variance. In the first row, Noise2Self recovers the outline of the camera. In the second, much of the noise remains. The scores under the images describe this example only.

## Experiment

This notebook reproduces the loss identity in [Noise2Self, Batson and Royer, ICML 2019](https://proceedings.mlr.press/v97/batson19a.html) with a Gaussian filter, then tests a small PyTorch CNN. The architecture and data differ from the original benchmark.

* Split 14 grayscale images from [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html) into 10 training and 4 test images before extracting patches.
* Train each CNN for 800 updates on CPU. Compare noisy and clean targets with the same masks, then remove the mask for a fully supervised reference.
* Test three noise levels with five draws per image. Compare against Gaussian filtering and non-local means.

## Results

Average scores at a noise standard deviation of 25 on a 0 to 255 scale. Higher values are better.

| Method | Independent PSNR (dB) | SSIM | Correlated PSNR (dB) | SSIM |
| --- | ---: | ---: | ---: | ---: |
| Noisy | 20.59 | 0.348 | 20.59 | 0.364 |
| Gaussian | 28.12 | 0.722 | 23.63 | 0.495 |
| Non-local means | 30.52 | 0.805 | 26.64 | 0.684 |
| Noise2Self | 28.49 | 0.747 | 20.60 | 0.359 |
| Masked supervised | 28.77 | 0.760 | 25.10 | 0.619 |
| Supervised | 29.06 | 0.764 | 25.36 | 0.635 |

Noise2Self gained **7.90 dB** with independent noise and **0.01 dB** with correlated noise. Keeping the same mask but switching to clean training targets improved the correlated result by **4.50 dB**.

Non-local means achieved the best average PSNR. It received the true noise level. The CNNs did not. Four test images and one training seed limit how far these results generalize.

![PSNR and SSIM across three noise levels](results/metrics.png)

[Scores for each image and noise draw](results/scores.csv) · [Loss identity](results/identity.png) · [Histology error maps](results/errors.png)

## Run

Use Python 3.11 in a virtual environment.

```bash
python -m pip install -r requirements.txt
```

Open `Noise2Self.ipynb` in Jupyter or VS Code, select the environment and run all cells. The images ship with scikit-image. The notebook writes the figures and scores to `results/`.
