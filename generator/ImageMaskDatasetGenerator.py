# Copyright 2026 antillia.com Toshiyuki Arai
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
# ImageMaskDatasetGenerator.py

import os
import cv2
import glob
import nibabel as nib
import shutil
import traceback
import numpy as np
import traceback

class ImageMaskDatasetGenerator:

  def __init__(self):
    self.RESIZE = (512,512)
    # MASKS BGR colors
    # Left-Lung: cyan, Right-Lung: yellow, Infection: dark_red
    self.LUNG_LEFT  = (210,210, 0)  
    self.LUNG_RIGHT = (0,210, 210)
    self.INFECTION  = (20,20, 210)

  def colorize_mask(self, mask):
    h, w = mask.shape[:2]
    colorized = np.zeros((h, w, 3), dtype=np.uint8) 
    colorized[np.equal(mask, 1)] =  self.LUNG_LEFT
    colorized[np.equal(mask, 2)] =  self.LUNG_RIGHT
    colorized[np.equal(mask, 3)] =  self.INFECTION

    return colorized

  def normalize(self, data):
    data_min = data.min()
    data_max = data.max()
    if data_max - data_min != 0:
      normalized = ((data - data_min) / (data_max - data_min) * 255).astype(np.uint8)
    else:
      normalized = np.zeros_like(data, dtype=np.uint8)
    return normalized
   

  def generate(self, images_dir, masks_dir, output_images_dir, output_masks_dir):

     image_files = sorted(glob.glob(images_dir + "/*.nii"))
     mask_files  = sorted(glob.glob(masks_dir  + "/*.nii"))
     
     num = len(mask_files) 
     print("Number of mask_files", num)
     index = 10000
     for i in range(num):
       index += 1
       image_file = image_files[i]
       mask_file  = mask_files [i]

       nii_mask = nib.load(mask_file)
       masks = nii_mask.get_fdata()
       h, w, n = masks.shape
       print(masks.shape)

       nii_img = nib.load(image_file)
       images = nii_img.get_fdata()
       h, w, m = images.shape
       print(images.shape)

       if n != m:
          raise Exception("Unmatched the number of images and masks")
       
       for j in range(n):
         mask = masks[:, :, j]
         if mask.any() > 0:          
           mask = cv2.rotate(mask, cv2.ROTATE_90_COUNTERCLOCKWISE)
           mask = cv2.resize(mask, self.RESIZE)
           mask  = self.colorize_mask(mask)
           
           image = images[:, :, j]
           image = self.normalize(image)
           image = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
           image = cv2.resize(image, self.RESIZE)

           filename = str(index) + "_" + str(j) + ".png"
  
           mask_filepath = os.path.join(output_masks_dir, filename) 
           cv2.imwrite(mask_filepath, mask)
           print("Saved ", mask_filepath)
 
           image_filepath = os.path.join(output_images_dir, filename) 
           cv2.imwrite(image_filepath, image)
           print("Saved ", image_filepath)
         else:
           print("Skipped an empty mask.")

if __name__ == "__main__":
  try:
    images_dir = "./ct_scans/"
    masks_dir  = "./lung_and_infection_mask/"
    output_dir = "./COVID-19-CT-master"
    if os.path.exists(output_dir):
      shutil.rmtree(output_dir)
    output_images_dir = os.path.join(output_dir, "images")
    output_masks_dir = os.path.join(output_dir, "masks")
    os.makedirs(output_images_dir)
    os.makedirs(output_masks_dir)
    
    generator = ImageMaskDatasetGenerator()
    generator.generate(images_dir, masks_dir, output_images_dir, output_masks_dir)
  except:
    traceback.print_exc()


                   
      

