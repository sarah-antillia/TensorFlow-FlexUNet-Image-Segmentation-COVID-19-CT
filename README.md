<h2>TensorFlow-FlexUNet-Image-Segmentation-COVID-19-CT (2026/12/03)</h2>
Sarah T. Arai<br>
Software Laboratory antillia.com<br><br>
This is the first experiment of Image Segmentation for <b>COVID-19-CT </b>
 based on
our <a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model">TensorFlowFlexUNet Model</a>
 (<b>TensorFlow Flexible UNet Image Segmentation Model for Multiclass</b>) and a 512x512-pixel PNG 
<a href="https://drive.google.com/file/d/16uxZ3sZiIfQTGzDiEI_tDMR62LK6y7up/view?usp=sharing">
<b>COVID-19-CT-ImageMask-Dataset.zip
</b>
</a>
which was derived by us from the following Kaggle dataset:<br><br>
<a href="https://www.kaggle.com/datasets/andrewmvd/covid19-ct-scans">
COVID-19 CT scans
</a> by Larxel.
<br><br>
<hr>
<b>Actual Image Segmentation for COVID-19-CT Images of 512x512 pixels</b><br>
As shown below, the inferred masks resemble the ground-truth masks. <br>
<br>
<b>rgb_map = {Left lung: cyan, Right lung: yellow, Infection: dark_red}</b>
<br><br>
<table>
<tr>
<th width="320" height="auto">Input: image</th>
<th width="320" height="auto">Mask (ground_truth)</th>
<th width="320" height="auto">Prediction: inferred_mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10001_108.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10001_108.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10001_108.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10001_144.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10001_144.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10001_144.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10006_72.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10006_72.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10006_72.png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<br>
<h3>1. Dataset Citation</h3>
The dataset used here was derived from the following Kaggle dataset:<br><br>
<a href="https://www.kaggle.com/datasets/andrewmvd/covid19-ct-scans">
COVID-19 CT scans
</a> <br>
<b>20 CT scans and expert segmentations of patients with COVID-19</b> <br>
by Larxel.
<br><br>
The following explanation was taken the website above.
<br><br>
<b>About Dataset</b><br>
CT scans plays a supportive role in the diagnosis of COVID-19 and is a key procedure for determining the severity that the patient finds himself in.
Models that can find evidence of COVID-19 and/or characterize its findings can play a crucial role in optimizing diagnosis and treatment, especially in areas with a shortage of expert radiologists.
<br>
This dataset contains 20 CT scans of patients diagnosed with COVID-19 as well as segmentations of lungs and infections made by experts.
<br><br>
<b>Data sources</b><br>
[1] - Paiva, O., 2020. CORONACASES.ORG - Helping Radiologists To Help People In More Than 100 Countries! | Coronavirus Cases - 冠状病毒病例. [online] Coronacases.org. Available at: <link> [Accessed 20 March 2020].
<br><br>
[2] - Glick, Y., 2020. Viewing Playlist: COVID-19 Pneumonia | Radiopaedia.Org. [online] Radiopaedia.org. Available at: <link> [Accessed 20 April 2020].
<br><br>
<b>Expert Annotations</b><br>
[3] - Ma Jun, Ge Cheng, Wang Yixin, An Xingle, Gao Jiantao, Yu Ziqi, … He Jian. (2020). COVID-19 CT Lung and Infection Segmentation Dataset (Version Verson 1.0) [Data set]. Zenodo. DOI
<br><br>
<b>Licenses</b><br>
Coronacases (CC BY NC 3.0) <br>
Radiopedia (CC BY NC SA 3.0) <br>
Annotations (CC BY 4.0)
<br>
<br>
<h3>
2. COVID-19-CT ImageMask Dataset
</h3>
<h3>2.1 Download ImageMask Dataset</h3>
 If you would like to train this COVID-19-CT Segmentation model,
 please download our ImageMaskDataset from the Google Drive:  
 <a href="https://drive.google.com/file/d/16uxZ3sZiIfQTGzDiEI_tDMR62LK6y7up/view?usp=sharing">
COVID-19-CT-ImageMask-Dataset.zip</a>.
Expand the downloaded and put it under the <b>./dataset</b> folder.
<br>
<pre>
./dataset
└─COVID-19-CT
    ├─test
    │   ├─images
    │   └─masks
    ├─train
    │   ├─images
    │   └─masks
    └─valid
         ├─images
         └─masks
</pre>
<br>
<b>COVID-19-CT Statistics</b><br>
<img src ="./projects/TensorFlowFlexUNet/COVID-19-CT/COVID-19-CT_Statistics.png" width="512" height="auto"><br>
<br>
As shown above, the number of images in the training and valid datasets is not large enough to use for the
 training set of our segmentation model.
<br>
<br>
<h3>2.2 Derivation of ImageMask Dataset</h3>
The folder structure of the original train dataset is as follows.
<pre>
./COVID-19 CT scans\archive
  ├─ct_scans
  │   ├─coronacases_org_001.nii
...
  │   └─radiopaedia_org_covid-19-pneumonia-36_86526_0-dcm.nii
  ├─infection_mask
  │   ├─coronacases_001.nii
...
  │   └─radiopaedia_40_86625_0.nii
  ├─lung_and_infection_mask
  │   ├─coronacases_org_001.nii
...
  │   └─radiopaedia_40_86625_0.nii
  └─lung_mask
       ├─oronacases_org_001.nii
...
       └─radiopaedia_40_86625_0.nii
</pre>
We generated our own COVID-19-CT dataset from all pairs of *.nii files in <b>ct_scans</b> and <b>lung_and_infection_mask</b> folders
by using a simple Python script <a href="./generator/ImageMaskDatasetGenerator.py">ImageMaskDatasetGenerator.py</a>.
<br><br>
<h3>2.3 Train Sample Images and Masks</h3>
<b>Train_sample_images</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/train_images_sample.png" width="1024" height="auto">
<br>
<b>Train_sample_masks</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/train_masks_sample.png" width="1024" height="auto">
<br>
<h3>
3. Train TensorFlowFlexUNet Model
</h3>
 We trained the COVID-19-CT TensorFlowFlexUNet model using the following
<a href="./projects/TensorFlowFlexUNet/COVID-19-CT/train_eval_infer.config"> <b>train_eval_infer.config</b></a> file. <br>
Please move to ./projects/TensorFlowFlexUNet/COVID-19-CT and run the following bat file.<br>
<pre>
>1.train.bat
</pre>
This runs the following command.<br>
<pre>
>python ../../../src/TensorFlowFlexUNetTrainer.py ./train_eval_infer.config
</pre>
<hr>
<b>Model parameters</b><br>
Defined a small <b>base_filters=16 </b> and large <b>base_kernels=(11,11)</b> for the first Conv Layer of Encoder Block of 
<a href="./src/TensorFlowFlexUNet.py">TensorFlowFlexUNet.py</a> 
and a large <b>num_layers=8</b> (including a bridge between Encoder and Decoder Blocks).
<pre>
[model]
; You may specify your own UNet class derived from our TensorFlowFlexModel
model         = "TensorFlowFlexUNet"
generator     =  False
image_width    = 512
image_height   = 512
image_channels = 3
num_classes    = 4
base_filters   = 16
base_kernels   = (11,11)
num_layers     = 8
dropout_rate   = 0.05
dilation       = (1,1)
</pre>
<b>Learning rate</b><br>
Defined a small learning rate.  
<pre>
[model]
learning_rate  = 0.00007
</pre>
<b>Loss and metrics functions</b><br>
Specified "categorical_focal_dice_loss" and <a href="./src/dice_coef_multiclass.py">"dice_coef_hybrid"</a>.<br>
<pre>
[model]
loss           = "categorical_focal_dice_loss"
metrics        = ["dice_coef_hybrid"]
hybrid_alpha   = 1.6
hybrid_beta    = 0.4
</pre>
<b>Dataset class</b><br>
Specifed <a href="./src/ImageCategorizedMaskDataset.py">ImageCategorizedMaskDataset</a> class.<br>
<pre>
[dataset]
class_name    = "ImageCategorizedMaskDataset"
</pre>
<br>
<b>Learning rate reducer callback</b><br>
Enabled the learning_rate_reducer callback and a small reducer_patience.
<pre> 
[train]
learning_rate_reducer = True
reducer_factor     = 0.4
reducer_patience   = 4
</pre>
<b>Early stopping callback</b><br>
Enabled early stopping callback with the patience parameter.
<pre>
[train]
patience      = 10
</pre>
<b>RGB Color map</b><br>
Specified RGB color map dict for COVID-19-CT 4 classes.<br>
<pre>
[mask]
mask_datatype= "categorized"
mask_file_format = ".png"
;COVID-19-CT RGB color map dict for 1+3 classes.
; Background: black,   Left lung: cyan, Right lung: yellow, Infection: dark_red
rgb_map = {(0,0,0):0, (0,210,210):1, (210,210,0):2, (210,20,20):3,}
</pre>

<b>Epoch change inference callback</b><br>
Enabled <a href="./src/EpochChangeInferencer.py">epoch_change_infer callback</a></b>.<br>
<pre>
[train]
epoch_change_infer       = True
epoch_change_infer_dir   =  "./epoch_change_infer"
num_infer_images         = 6
</pre>

By using this callback, on every epoch change, the inference procedure can be called
 for 6 images in the <b>mini_test</b> folder. This will help you confirm how the predicted mask changes 
 at each epoch during your training process.<br> 
<br> 
<!--
As shown below, early in the model training, the predicted masks from our FlexUNet segmentation model showed 
discouraging results.
 However, as training progressed through the epochs, the predictions gradually improved. 
 <br> 
<br>
-->
<b>Epoch_change_inference output at starting (epoch 1,2,3)</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/epoch_change_infer_at_start.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at middlepoint (epoch 20,21,22)</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/epoch_change_infer_at_middle.png" width="1024" height="auto"><br>
<br>
<b>Epoch_change_inference output at ending (epoch 40,41,42)</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/epoch_change_infer_at_end.png" width="1024" height="auto"><br>
<br>
In this experiment, the training process was stopped at epoch 42 by EarlyStoppingCallback.<br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/train_console_output_at_epoch42.png" width="1024" height="auto"><br>
<br>
<a href="./projects/TensorFlowFlexUNet/COVID-19-CT/eval/train_metrics.csv">train_metrics.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/eval/train_metrics.png" width="520" height="auto"><br>
<br>
<a href="./projects/TensorFlowFlexUNet/COVID-19-CT/eval/train_losses.csv">train_losses.csv</a><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/eval/train_losses.png" width="520" height="auto"><br>
<br>
<h3>
4. Evaluation
</h3>
Please move to <b>./projects/TensorFlowFlexUNet/COVID-19-CT</b> folder,
and run the following bat file to evaluate the TensorFlowUNet model for COVID-19-CT.<br>
<pre>
>./2.evaluate.bat
</pre>
This runs the following command.
<pre>
>python ../../../src/TensorFlowFlexUNetEvaluator.py ./train_eval_infer.config
</pre>

Evaluation console output:<br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/evaluate_console_output_at_epoch42.png" width="1024" height="auto">
<br><br>Image-Segmentation-COVID-19-CT

<a href="./projects/TensorFlowFlexUNet/COVID-19-CT/evaluation.csv">evaluation.csv</a><br>
The loss (categorical_focal_dice_loss) on this COVID-19-CT/test was low, and dice_coef_hybrid was high, as shown below.
<br>
<pre>
categorical_focal_dice_loss,0.0205
dice_coef_hybrid,0.9516
</pre>
<br>
<h3>
5. Inference
</h3>
Please move to <b>./projects/TensorFlowFlexUNet/COVID-19-CT</b> folder
and run the following bat file to infer segmentation regions for images using the trained TensorFlowUNet model for COVID-19-CT.<br>
<pre>
>./3.infer.bat
</pre>
This runs the following command.
<pre>
>python ../../../src/TensorFlowFlexUNetInferencer.py ./train_eval_infer.config
</pre>
<hr>
<b>mini_test_images</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/mini_test_images.png" width="1024" height="auto"><br>
<b>mini_test_mask(ground_truth)</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/mini_test_masks.png" width="1024" height="auto"><br>

<hr>
<b>Inferred test masks</b><br>
<img src="./projects/TensorFlowFlexUNet/COVID-19-CT/asset/mini_test_output.png" width="1024" height="auto"><br>
<br>
<hr>
<b>Enlarged images and masks for COVID-19-CT Images of 512x512 pixels</b><br>
As shown below, the inferred masks look similar to the ground truth masks.<br>
<br>
<b>rgb_map = {Left lung: cyan, Right lung: yellow, Infection: dark_red}</b>
<br><br>
<table>
<tr>
<th width="320" height="auto">Image</th>
<th width="320" height="auto">Mask (ground_truth)</th>
<th width="320" height="auto">Inferred-mask</th>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10002_37.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10002_37.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10002_37.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10002_124.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10002_124.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10002_124.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10003_101.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10003_101.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10003_101.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10004_138.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10004_138.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10004_138.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10004_141.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10004_141.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10004_141.png" width="320" height="auto"></td>
</tr>
<tr>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/images/10008_88.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test/masks/10008_88.png" width="320" height="auto"></td>
<td><img src="./projects/TensorFlowFlexUNet/COVID-19-CT/mini_test_output/10008_88.png" width="320" height="auto"></td>
</tr>
</table>
<hr>
<br>
<h3>
References
</h3>
<b>1. Automated segmentation of COVID-19 lesions in CT scans using attention U-net with hybrid loss functions</b><br>
Samy Bakheet, Rehab Youssef, Mahmoud H. Mofaddel, Moatamad Hassan & Asma Alshehri<br>
<a href="https://www.nature.com/articles/s41598-025-26090-1">
https://www.nature.com/articles/s41598-025-26090-1
</a>
<br><br>
<b>2. Segmentation of COVID-19 Lesions in CT Images</b><br>
Joana Rocha, Sofia Pereira, Aurélio Campilho, Ana Maria Mendonça<br>
<a href="https://ieeexplore.ieee.org/document/9508520">
https://ieeexplore.ieee.org/document/9508520
</a>
<br><br>
<b>3. COVID-19 Lesion Segmentation Using Lung CT Scan Images: Comparative Study Based on Active Contour Models</b><br>
Younes Akbari, Hanadi Hassen, Somaya Al-Maadeed and Susu M. Zughaier<br>
<a href="https://www.mdpi.com/2076-3417/11/17/8039">
https://www.mdpi.com/2076-3417/11/17/8039
</a>
<br><br>
<b>4. Semantic segmentation of COVID-19 lesions with a multiscale dilated convolutional network</b><br>
Jianxiong Zhang, Xuefeng Ding, Dasha Hu & Yuming Jiang<br>
<a href="https://www.nature.com/articles/s41598-022-05527-x?fromPaywallRec=false">
https://www.nature.com/articles/s41598-022-05527-x?fromPaywallRec=false
</a>
<br><br>
<b>5. TensorFlow-FlexUNet-Image-Segmentation-COVID-19-Infection</b><br>
Toshiyuki Arai<br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-COVID-19-Infection">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-COVID-19-Infection
</a>
<br><br>
<b>6. TensorFlow-FlexUNet-Image-Segmentation-Model</b><br>
Toshiyuki Arai<br>
<a href="https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model">
https://github.com/sarah-antillia/TensorFlow-FlexUNet-Image-Segmentation-Model
</a>
<br><br>
