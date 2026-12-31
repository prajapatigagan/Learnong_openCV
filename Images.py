import cv2

# Images Read..
img=cv2.imread('young-girl.png')
print(img)

# Images show
cv2.imshow('young-girl',img)
cv2.waitKey(0)

# images store
cv2.imwrite('output.png',img)

# Propertiess
print(img.shape)

# Color changes 
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
cv2.imshow('Gray Image',gray)
cv2.waitKey(0)
cv2.imwrite('gray_image.jpg',gray)

print(gray.shape)

normal=cv2.cvtColor(gray,cv2.COLOR_GRAY2BGR)
cv2.imwrite('Normal_image.jpg',normal)


# resize Images
resized=cv2.resize(img,(2000,2000))
cv2.imwrite('resized_images.jpg',resized)

crop=img[50:150,50:150]
cv2.imwrite('cropped_images.jpg',crop)


# Rotates
rotated=cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)
rotated=cv2.rotate(img,cv2.ROTATE_90_COUNTERCLOCKWISE)
cv2.imshow('young-girl',rotated)
cv2.waitKey(0)


# Rectangle Images
rectangle=cv2.rectangle(img,(50,50),(100,100),(0,255,0),3)
cv2.imshow('young-girl',rectangle)
cv2.waitKey(0)

# Circle
Circle=cv2.circle(img,(90,90),60,(155,10,10),10)
cv2.imshow('young-girl',Circle)
cv2.waitKey(0)


# Text
text = cv2.putText(img,'Hello OpenCV',(50, 500),cv2.FONT_HERSHEY_SIMPLEX,5,(0, 0, 255),100)
cv2.imshow('young-girl',text)
cv2.waitKey(0)


# # all privious window removes
cv2.distrouAllWindow()