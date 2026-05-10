class graph:
    def __init__(self,nodes):
        self.numberofnodes = nodes
        self.adjacency_list = []
        for i in range(self.numberofnodes):
            self.adjacency_list.append([])
        print(self.adjacency_list)
    def create_edge(self,node1,node2):
        self.adjacency_list[node2].append(node1)
        self.adjacency_list[node1].append(node2)
        print (self.adjacency_list)
    def breadthfirstsearch(self,node):
        visited = [node]
        adj_elements = [node]
        while len(adj_elements) > 0:
            x = adj_elements.pop(0)
            for i in self.adjacency_list[x]:
                if i not in visited:
                    visited.append(i)
                    adj_elements.append(i)
        print(visited)
    def depthfirstsearch(self,node,visited,counter):
        visited = visited
        results = []
        counter = counter
        stack = [node]
        while len(stack)> 0:
            x = stack.pop()
            visited.append(x)
            results.append(x)
            for i in self.adjacency_list[x]:
                if i not in visited and i not in stack:
                    stack.append(i)
        print(results)
        print (visited)
        #print(counter)
        if len(visited) != len(self.adjacency_list):
            counter = counter+1
            for i in range(len(self.adjacency_list)-1):
                if i not in visited:                
                    self.depthfirstsearch(i,visited,counter)
            
            #return ("Not all nodes visited")
        """if len(visited) == len(self.adjacency_list):
            #return ("all nodes visited")
            #print(counter)"""
        return counter
    def cycle(self,node,visited):
        visited = visited
        results = []

        stack = [node]
        while len(stack)> 0:
            x = stack.pop()
            visited.append(x)
            results.append(x)
            for i in self.adjacency_list[x]:
                if i not in visited and i not in stack:
                    stack.append(i)
        print(results)
        x = results.pop()
        z = results[0]
        if z in self.adjacency_list(x):
            print("Cycle found")
        else:
            print("no cycles")



            
    
    def targetsearch(self,node,target_node):
        visited = [node]
        adj_elements = [node]
        while len(adj_elements) > 0:
            if target_node in visited:
                print(str(target_node)+" is found")
                print(visited)
                break
        
            x = adj_elements.pop(0)
            for i in self.adjacency_list[x]:
                if i not in visited:
                    visited.append(i)
                    adj_elements.append(i)
            
        

        """for i in visited:
            if i == target_node:
                print(str(target_node)+" is found")
                break
            else:
                print("target node not found")"""
        












graph1 = graph(6)

graph1.create_edge(0,1)
graph1.create_edge(0,2)
graph1.create_edge(0,3)
graph1.create_edge(3,1)
graph1.create_edge(4,5)
graph1.create_edge(5,4)


#graph1.breadthfirstsearch(0)
"""graph1.breadthfirstsearch(1)
graph1.breadthfirstsearch(2)
graph1.breadthfirstsearch(3)"""

#graph1.targetsearch(0,1)



print("The number of connected components is "+str(graph1.depthfirstsearch(0,[],1)))
    

graph1.cycle(0,[])





