import cv2

image = cv2.imread('pg.png')

if image is None:
    print("Error: Image not found.")
else:

    resized_image1 = cv2.resize(image, (200, 200))
    cv2.imshow('Small Image', resized_image1)

    resized_image2 = cv2.resize(image, (400, 400))
    cv2.imshow('Medium Image', resized_image2)

    resized_image3 = cv2.resize(image, (600, 600))
    cv2.imshow('Large Image', resized_image3)

    key = cv2.waitKey(0)

    if key == ord('s'):

        cv2.imwrite('input_image_small.png', resized_image1)
        cv2.imwrite('input_image_medium.png', resized_image2)
        cv2.imwrite('input_image_large.png', resized_image3)

        print("Images saved successfully!")

    else:
        print("Images not saved")

    cv2.destroyAllWindows()