import cv2 

image=cv2.imread("C:\\Users\\berza\\OneDrive\\Documenten\\cv\\utility funtions 2\\pikachu.jpg")
cv2.imshow("original",image)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray_img=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("gray image",gray_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
#gray scaling without using open built in cv function

img2=cv2.imread("C:\\Users\\berza\\OneDrive\\Documenten\\cv\\utility funtions 2\\pikachu.jpg")
(row,col)=img2.shape[0:2]


for i in range (row):
    for j in range(col):
        gray=int(0.33*img2[i,j][0] +0.33*img2[i,j][1]+0.33*img2[i,j][2])
        img2[i,j]=[gray,gray,gray]
cv2.imshow("grayer",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()

#rotating the image
img3=cv2.imread("C:\\Users\\berza\\OneDrive\\Documenten\\cv\\utility funtions 2\\pikachu.jpg")
(rows,colom)=img3.shape[:2]

r=cv2.getRotationMatrix2D((colom/2, rows/2),45,1)

s=cv2.warpAffine(img3,r,(colom,rows))

cv2.imwrite("result.jpg",s)
