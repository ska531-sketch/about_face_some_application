#載入我需要的模組
import numpy as np
import cv2 as cv

#載入圖片
img_front=cv.imread('front_photo.jpg') #正臉照片
assert img_front is not None, "file could not be read, check with os.path.exists()" #檢查照片是否載入成功
img_beard=cv.imread('Beard.png',cv.IMREAD_UNCHANGED) #鬍子照片,後面是我讓他保留透明度,後續要用alpha 通道應用
img_Glass=cv.imread('glass.png',cv.IMREAD_UNCHANGED) #眼鏡照片
assert img_beard is not None , "beard file could not be read, check it "
assert img_Glass is not None , "glass file could not be read, check it "

#回乎函數,為了找座標
def find_point(event, x, y, flags, params): 
    if event == cv.EVENT_LBUTTONDOWN: #點滑鼠左鍵
        print(f"點擊座標: [{x}, {y}]") 
        point.append([x, y])  #把當時座標加到Point陣列中

        cv.circle(img_copy, (x, y), 10, (0, 0, 255), -1) #點左鍵時,會表示點擊地方的圖示
        cv.imshow("Select Points", img_copy) #出現視框


my_photo=img_front
my_photos=[img_Glass, img_beard]
canvas = my_photo.copy() #canvas 表示是我複製出的照片(正臉)

for i in range(len(my_photos)):
    #找座標
    point=[]
    img_copy = my_photos[i].copy() #把我要貼的貼圖複製
    print(f"請在第 {i+1} 個零件圖上點 3 個點")
    cv.namedWindow("Select Points", cv.WINDOW_NORMAL) 
    cv.resizeWindow("Select Points", 600, 400) #設定視框大小
    cv.imshow("Select Points", img_copy) #展示
    cv.setMouseCallback("Select Points", find_point) #連接回乎函數
    cv.waitKey(0) #等待,為了視框不要瞬間消失
    pts_src = np.float32(point) #設定我點的這個點為要貼上去的
    cv.destroyWindow("Select Points") ## 關閉"Select Points"視窗

    point = []
    img_copy = canvas.copy() #把臉畫布再複製一次
    print(f"請在畫布(臉)上點 3 個對應點")
    cv.namedWindow("Select Points", cv.WINDOW_NORMAL)
    cv.resizeWindow("Select Points", 600, 800) #設定視框大小
    cv.imshow("Select Points", img_copy) #展示
    cv.setMouseCallback("Select Points", find_point) #連接回乎函數
    cv.waitKey(0) #等待,為了視框不要瞬間消失
    pts_dst = np.float32(point) #設定我點的這個點為被貼的
    cv.destroyWindow("Select Points") ## 關閉"Select Points"視窗

    #計算轉移矩陣
    M = cv.getAffineTransform(pts_src, pts_dst) #算出貼上去的轉移矩陣
   
    h = canvas.shape[0] #計算出臉畫布的高
    w = canvas.shape[1] #計算出臉畫布的寬
    width = int(w) #這兩行為轉換
    height = int(h)
    
    #轉換和合併
    warped = cv.warpAffine(my_photos[i], M, (w, h)) #仿射轉換,將我的貼圖根據轉移矩陣M,變化成臉畫布的坐標系
    part_bgr = warped[:, :, 0:3].astype(float) #提取wared的三原色
    alpha = (warped[:, :, 3] / 255.0).reshape(h, w, 1) #提取其透明度,並正規劃0 to 1,在重塑形狀為(h, w, 1),為了後續的運算(Broadcasting)
    canvas = canvas.astype(float) #弄為浮點數
    canvas = (part_bgr * alpha) + (canvas * (1 - alpha)) #要貼圖不透明(=1)的地方+canvas中對應貼圖透明的地方
    #就是當alpha=1時保留貼圖顏色,而alpha=0則是我的臉畫布顏色
    canvas = canvas.astype(np.uint8) #將影像轉回 8 位元無符號整數,以免顏色錯誤

#呈現結果
cv.namedWindow("front photo final result", cv.WINDOW_NORMAL)
cv.resizeWindow("front photo final result", 600, 800)
cv.imshow("front photo final result", canvas)
cv.waitKey(0)

#以下是另一組歪頭照片,就只是把正臉照變成歪頭旋轉照在執行一次
img_rotate=cv.imread('rotate.jpg')
assert img_rotate is not None, "file could not be read, check with os.path.exists()"

my_photo=img_rotate
my_photos=[img_Glass, img_beard]
canvas = my_photo.copy()

for i in range(len(my_photos)):
    point=[]
    img_copy = my_photos[i].copy()
    print(f"請在第 {i+1} 個零件圖上點 3 個點")
    cv.namedWindow("Select Points", cv.WINDOW_NORMAL)
    cv.resizeWindow("Select Points", 600, 400)
    cv.imshow("Select Points", img_copy)
    cv.setMouseCallback("Select Points", find_point)
    cv.waitKey(0)
    pts_src = np.float32(point)
    cv.destroyWindow("Select Points")

    point = []
    img_copy = canvas.copy()
    print(f"請在畫布(臉)上點 3 個對應點")
    cv.namedWindow("Select Points", cv.WINDOW_NORMAL)
    cv.resizeWindow("Select Points", 600, 800)
    cv.imshow("Select Points", img_copy)
    cv.setMouseCallback("Select Points", find_point)
    cv.waitKey(0)
    pts_dst = np.float32(point)
    cv.destroyWindow("Select Points")

    M = cv.getAffineTransform(pts_src, pts_dst)

    h = canvas.shape[0] 
    w = canvas.shape[1] 
    width = int(w)
    height = int(h)

    warped = cv.warpAffine(my_photos[i], M, (w, h))
    part_bgr = warped[:, :, 0:3].astype(float)
    alpha = (warped[:, :, 3] / 255.0).reshape(h, w, 1)
    canvas = canvas.astype(float)
    canvas = (part_bgr * alpha) + (canvas * (1 - alpha))
    canvas = canvas.astype(np.uint8)

cv.namedWindow("rotate photo final result", cv.WINDOW_NORMAL)
cv.resizeWindow("rotate photo final result", 600, 800)
cv.imshow("rotate photo final result", canvas)
cv.waitKey(0)














