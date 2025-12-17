from pulp import *

#membuat baris supply
gudang = ['A','B','C','D',]

supply = {"A": 200,"B": 300,"C": 400, "D": 100}


#membuat kolom demand
bars =  ["1","2","3","4"]

demand = {"1": 200,"2": 250,"3": 350,"4": 200}




#mengisi biaya transportasi
costs = [  # Bars
    # 1 2 3 4 
    [10, 8, 9, 9],  # A   gudang
    [12, 11, 10, 6],  # B
    [8, 4, 12, 8], #C
    [0,0,0,0], #D

]



costs_dict = makeDict([gudang, bars], costs, 0)

prob = LpProblem("studi kasus metode transportasi", LpMinimize)

Routes = [(w, b) for w in gudang for b in bars]

vars = LpVariable.dicts("Route", (gudang, bars), 0, None, LpInteger)

prob += (
    lpSum([vars[w][b] * costs_dict[w][b] for (w, b) in Routes]),
    "Sum_of_Transporting_Costs",
)

for w in gudang:
    prob += (
        lpSum([vars[w][b] for b in bars]) <= supply[w],
        f"Sum_of_Products_out_of_Warehouse_{w}",
    )

for b in bars:
    prob += (
        lpSum([vars[w][b] for w in gudang]) >= demand[b],
        f"Sum_of_Products_into_Bar{b}",
    )

# The problem is solved using PuLP's choice of Solver
prob.solve()

# The status of the solution is printed to the screen
print("Status:", LpStatus[prob.status])

# Each of the variables is printed with it's resolved optimum value
for v in prob.variables():
    print(v.name, "=", v.varValue)

# The optimised objective function value is printed to the screen
print("Total Cost of Transportation = ", value(prob.objective))

