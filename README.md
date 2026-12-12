# Noise2Self

Self-supervised image denoising inspired by [Noise2Self (Batson and Royer, ICML 2019)](https://proceedings.mlr.press/v97/batson19a.html). Can a neural network learn to remove noise using only noisy images?

## Method

Given $y=x+\varepsilon$, the network predicts hidden pixels from their neighbors. It minimizes MSE against the noisy values, not the clean image. Under zero-mean conditionally independent noise and J-invariance,

$$\mathbb E\|f(y)-y\|^2=\mathbb E\|f(y)-x\|^2+\mathbb E\|\varepsilon\|^2.$$

The noise term is constant. Correlated noise breaks the independence assumption, allowing the model to predict noise instead of signal.

## Experiments

| Notebook | Objective | Data |
| --- | --- | --- |
| [CNN](Noise2Self.ipynb) | Verify the loss identity and study noise correlation | 10 train / 4 test images |
| [U-Net](Noise2Self_UNet.ipynb) | Compare with Gaussian, NLM and BM3D | BSDS500: 200 train / 20 validation / 20 test |

Both compare noisy-target training with masked and full supervised training. The U-Net uses 16 masked passes at inference.

![Loss identity under independent and correlated noise](results/identity.png)

The CNN experiment numerically illustrates the identity: the clean and adjusted noisy losses select the same blur width under independent noise.

<!-- UNET_RESULTS_START -->
## U-Net results

Mean PSNR (dB) and SSIM on 20 held-out images at $\sigma=25/255$, after 2,500 updates per model.

| Method | Independent PSNR | SSIM | Correlated PSNR | SSIM |
| --- | ---: | ---: | ---: | ---: |
| Noisy | 20.39 | 0.455 | 20.33 | 0.487 |
| Gaussian | 26.16 | 0.729 | 21.81 | 0.513 |
| NLM | 27.17 | 0.761 | 23.70 | 0.629 |
| BM3D | **28.49** | **0.823** | 21.60 | 0.517 |
| Noise2Self | 25.94 | 0.733 | 19.97 | 0.450 |
| Masked supervised | 26.48 | 0.740 | 24.53 | 0.683 |
| Supervised | 28.10 | 0.809 | **25.44** | **0.761** |

![Denoising comparison](results/unet/comparison.png)

Noise2Self improves PSNR by **5.55 dB** under independent noise, but loses 0.37 dB under correlated noise. BM3D is 2.55 dB better under independent noise (95% paired bootstrap interval for Noise2Self minus BM3D: [-2.88, -2.25] dB).

[PSNR plot](results/unet/psnr.png) | [SSIM plot](results/unet/ssim.png) | [Training curves](results/unet/training.png) | [Detailed scores](results/unet/scores.csv) | [Statistical comparisons](results/unet/paired_comparison.csv)
<!-- UNET_RESULTS_END -->

## Conclusion

The experiments illustrate why noise independence matters. They do not reproduce the paper's superiority over classical methods. The CNN also gains 7.90 dB on independent noise and only 0.01 dB on correlated noise at the same noise level. The datasets, noise distributions and architectures differ from the original study; the U-Net benchmark uses one training seed.

[CNN results](results/scores.csv) | [CNN metric plots](results/metrics.png)

## Run

Python 3.11:

```bash
python -m pip install -r requirements.txt
```

Open either notebook and run all cells. BSDS500 downloads automatically. CPU is supported; for U-Net training, a CUDA-enabled PyTorch build is recommended if a GPU is available.
