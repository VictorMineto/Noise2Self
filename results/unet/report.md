## U-Net results

BSDS500: 200 training, 20 validation and 20 test images. 2500 updates per model, 1 noise draw(s) per test image, seed 42. Noise sigma = 25/255.

| Method | Independent PSNR | Independent SSIM | Correlated PSNR | Correlated SSIM |
| --- | ---: | ---: | ---: | ---: |
| Noisy | 20.39 | 0.455 | 20.33 | 0.487 |
| Gaussian | 26.16 | 0.729 | 21.81 | 0.513 |
| NLM | 27.17 | 0.761 | 23.70 | 0.629 |
| BM3D | 28.49 | 0.823 | 21.60 | 0.517 |
| Noise2Self | 25.94 | 0.733 | 19.97 | 0.450 |
| Masked supervised | 26.48 | 0.740 | 24.53 | 0.683 |
| Supervised | 28.10 | 0.809 | 25.44 | 0.761 |

PSNR in dB. Higher is better for both metrics.

* independent, Noise2Self minus Noisy: +5.55 dB (95% image-bootstrap interval [+4.80, +6.30]).
* independent, Noise2Self minus BM3D: -2.55 dB (95% image-bootstrap interval [-2.88, -2.25]).
* independent, Noise2Self minus NLM: -1.23 dB (95% image-bootstrap interval [-1.49, -0.99]).
* independent, Noise2Self minus Masked supervised: -0.54 dB (95% image-bootstrap interval [-0.64, -0.43]).
* correlated, Noise2Self minus Noisy: -0.37 dB (95% image-bootstrap interval [-0.48, -0.25]).
* correlated, Noise2Self minus BM3D: -1.64 dB (95% image-bootstrap interval [-1.75, -1.51]).
* correlated, Noise2Self minus NLM: -3.73 dB (95% image-bootstrap interval [-4.13, -3.33]).
* correlated, Noise2Self minus Masked supervised: -4.57 dB (95% image-bootstrap interval [-5.15, -3.98]).

The U-Net does not outperform both classical baselines on independent noise. The article's qualitative benchmark claim is not reproduced in this setting.

![Denoising comparison](results/unet/comparison.png)

![PSNR comparison](results/unet/psnr.png)

![SSIM comparison](results/unet/ssim.png)

[Training curves](results/unet/training.png) | [Per-image scores](results/unet/scores.csv) | [Paired comparisons](results/unet/paired_comparison.csv)
