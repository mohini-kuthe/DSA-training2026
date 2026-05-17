def findBiggestNumber(sampleArray):
    biggestNumber=sampleArray[0]                 #--->O(1)
    for index in range(1,len(sampleArray)):      #--->O(N)
        if sampleArray[index]>biggestNumber:     #--->O(1)
            biggestNumber = sampleArray[index]   #--->O(1)
    print(biggestNumber)                         #--->O(1)

sampleArray=[5,7,9,2,3,4]
findBiggestNumber(sampleArray)


#O(1)+O(1)+O(1)+O(1)+O(N)=O(N)

