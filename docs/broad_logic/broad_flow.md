
1. The first step will be generating datapoints for 3 different 2D clusters using Gaussian distribution so that the intersecting area of all 3 is the same as 1/3 of a singular group.

2. after the generation of the datapoints create a graph that shows all of the points, each in different color(red, green, blue), the  parameter around each cluster and highlight the are of those 3 cluster. how it both to the user and save it in an output folder as original_generation.png

3. in the ui shown to the user. the user should be able to drag around the clusters in order to move all datapoints of the dragged cluster together

4. after dragging the cluster the user should be able to "pop" the cluster which will create a new mean and deviation and either delete and generate new datapoints or move the existing datapoints. either way the end result should have the same ammount of datapoint as tthe original cluster. save a png of the graph before the pop as before_pop

5. after the pop use the k mean algorithm to find 3 groups and then compare the distance of each group from the original cluster and the differnce between the diviation compared to the original. take note that the 3rd "popped" group might no longer be a group. also save it to a png calld after_pop
