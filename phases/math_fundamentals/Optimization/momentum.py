def rosenbrock(params):
    x,y = params;
    return (1 -x) ** 2 + 100 * ( y -x ** 2) ** 2;

    
def rosenbrock_gradient(params):
    x,y = params;
    df_dx = -2*(1-x)  + 200*(y - x ** 2) * (-2 * x);
    df_dy =  200 * ( y -x ** 2);

    return [df_dx, df_dy]
class GradientDescent:
    def __init__(self,lr):
        self.lr = lr;
        
    def step(self,params,grads):
        return [p - self.lr* g for p,g in zip(params,grads)];

        
class SGDMomentum:
    def __init__(self,lr=0.001,momentum=0.9):
        self.lr = lr;
        self.momentum = momentum;
        self.velocity =None;
        

 def step(self, params, grads):
        if self.velocity is None:
            self.velocity = [0.0] * len(params)
        self.velocity = [
            self.momentum * v + g
            for v, g in zip(self.velocity, grads)
        ]
        return [p - self.lr * v for p, v in zip(params, self.velocity)]