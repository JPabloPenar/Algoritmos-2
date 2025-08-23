#PARTE 1

class Trie:
    def __init__(self):
        self.root = TrieNode()

class TrieNode:
    def __init__(self, key=None, parent=None):
        self.key = key
        self.parent = parent
        self.children = []
        self.isEndOfWord = False


def insert(T, element):
    if T.root is None:
        newRoot= TrieNode()
        T.root= newRoot
    return insertW(T.root,element,0)

def insertW(node, element, actual):
    if actual== len(element):
        node.isEndOfWord = True
        return
    
    for child in node.children:
        if child.key == element[actual]:
            return insertW(child, element, actual+1)
    
      
    newNode = TrieNode(key=element[actual], parent=node)
    node.children.append(newNode)
    return insertW(newNode, element, actual+1)

def search(T, element):
    if T.root == None:
        return False
    return searchW(T.root, element, 0)

def searchW(node, element, actual):
    
    if actual == len(element):
        return True
    if node.children == []:
        return False
    
    for child in node.children:
        if child.key == element[actual]:
            return(searchW(child, element, actual+1))
    
    return False

def delete(T, element):
    if T.root == None:
        return
    return deleteW(T.root, element, 0)

def deleteW(node, element, actual):

    if actual == len(element): #palabra encontrada
            if node.children != []: #la palabra a eliminar forma parte de otra palabra
                node.isEndOfWord = False
                return
            while node.key != None and len(node.children)<=1 and node.parent.isEndOfWord == False:
                sucessor=node
                node=node.parent #iteración hacía arriba
            if node.parent.isEndOfWord == True: #tiene que hacer una iteración más
                sucessor=node
                node=node.parent
            node.children.remove(sucessor)
            return
    if node.children == []:
        return
    for child in node.children:
        if child.key == element[actual]:
            return(deleteW(child, element, actual+1))
    return

def printTrie(node, level=0):
    prefix = " " * level  # indentación según nivel
    if node.key is not None:
        mark = "*" if node.isEndOfWord else ""
        print(f"{prefix}{node.key}{mark}")
    for child in node.children:
        printTrie(child, level+1)

#PARTE 2

#ej 4
def prefijoYLargo(T, prefijo, largo):
    if T.root == None:
        return
    return prefijoYLargoW(T.root, prefijo, largo, 0, 0, "", [])

def prefijoYLargoW(node, prefijo, largo, actual, acumulador, w, lista):
    if len(prefijo) == actual: #prefijo encontrado
        if len(w) == largo and node.isEndOfWord:
            lista.append(w)

        if len(w) < largo:
            for child in node.children:
                prefijoYLargoW(child, prefijo, largo, actual, acumulador + 1, w + child.key, lista)
        return lista

    if node.children == []:
        return lista

    for child in node.children: #buscar prefijo
        if child.key == prefijo[actual]:
            return prefijoYLargoW(child, prefijo, largo, actual + 1, acumulador, w + child.key, lista)
    return lista


#ej 5
def subTrie(T1, T2):
    if T1.root == None or T2.root == None:
        return True
    return subTrieW(T1.root, T2.root) or (T2.root, T1.root)

def subTrieW(a, b):
    if b is None:
        return True
    if a is None:
        return False
    for childB in b.children:
        found= False
        for childA in a.children:
            if childA.key == childB.key:
                found=True
                if subTrieW(childA, childB) == False:
                    return False 
        if found== False:
            return False
    return True
        


#ej 6
def palabrasInvertidas(T):
    if T.root is None:
        return False
    return palabrasInvertidasW(T.root, T.root, True)

def palabrasInvertidasW(highest, lowest, Last):
    
    if Last:
        if lowest.isEndOfWord and lowest != T.root:
            if palabrasInvertidasW(highest, lowest, False):
                return True
        for child in lowest.children:
            if palabrasInvertidasW(highest, child, True):
                return True
        return False

    if lowest.parent is None:
        return True

    for child in highest.children:
        if child.key == lowest.key:
            if palabrasInvertidasW(child, lowest.parent, False):
                return True
    return False

#ej 7
def autoCompletar(T, prefijo):
    if T.root == None:
        return
    return autoCompletarW(T.root, prefijo, 0, "")

def autoCompletarW(node, prefijo, actual, resto):
    
    if len(prefijo) == actual:
        if len(node.children) == 1:
            child = node.children[0]
            return autoCompletarW(child, prefijo, actual, resto + child.key)
        else:
            print(resto)
            return resto
    
    if actual < len(prefijo):
        for child in node.children:
            if prefijo[actual] == child.key:
                return autoCompletarW(child, prefijo, actual+1, resto)

    return resto


    


T= Trie()
insert(T, "PANDERETA")


print(autoCompletar(T, "PAN"))
