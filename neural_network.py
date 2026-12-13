import numpy
from math import e

def w_sum(inputs, weights, bias):
    inputs = numpy.array(inputs)
    weights = numpy.array(weights)
    weight_sum = numpy.dot(inputs, weights)
    result = weight_sum + bias
    
    return result

def tanh(i):
    numer = e ** (i) - e ** (-i)
    denom = e ** (i) + e ** (-i)
    return numer/denom

def relu(x):
    return max(0, x)

def neuron(inputs, weights, bias):
    ## get the weighted_sum
    weighted_sum = w_sum(inputs=inputs, weights=weights, bias=bias)
    ## apply the activation function 
    weighted_sum = tanh(weighted_sum)
    return (weighted_sum)

def layer_output(inputs, weight_list, biases):
    results=[]
    for index in range(len(weight_list)):
        weights = weight_list[index]
        bias = biases[index]
        results.append(neuron(inputs=inputs, weights=weights, bias=bias))
    return results

def forward(inputs, weights_layer, biases_layer):
    output = inputs
    for weights, biases in zip(weights_layer, biases_layer):
        output = layer_output(output, weights, biases)
    return output

def create_neural_network(details):
    # details = [2, 3, 3, 2]
    # 2 input neuruons, 3 hidden, then 3 hidden again, then 2 output 

    #each layer must have details[index] rows because thats how many neurons there are 
    weights = []
    biases = []
    inputs = numpy.random.randn(details[0])
    #each on of those rows must have details[index-1] rows becasue thats how many neurons

    for index in range(1, len(details)):
        #create array with details[index] and details[index - 1] elements in those rows
        weights.append(numpy.random.randn(details[index], details[index - 1]))
        biases.append(numpy.random.randn(details[index]))

    return [inputs, weights, biases]
    
wb = create_neural_network([3,5,5,5,5,1])

results = forward(
    inputs=wb[0],
    weights_layer= wb[1],
    biases_layer=wb[2]
)

print(results)

# row number = amount of neurons
# column nummber = amount of preivous neurons
# bias number in each row  n must correspond to the amoutn of rows in the layer n
# print(results)


