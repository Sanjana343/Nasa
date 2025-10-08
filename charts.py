# charts.py
# Simple matplotlib helpers to save summary charts
import matplotlib.pyplot as plt

def save_summary_charts(sim_results, out_prefix="summary"):
    totals = sim_results['totals']
    reused = totals['reused']
    leftover = totals['leftover']
    initial = totals['initial']
    used = [reused, leftover]
    labels = ['Reused', 'Leftover']

    # Pie chart
    plt.figure(figsize=(5,5))
    plt.pie(used, labels=labels, autopct='%1.1f%%', startangle=90)
    plt.title('Waste Reused vs Leftover')
    plt.savefig(f"{out_prefix}_pie.png", bbox_inches='tight')
    plt.close()

    # Bar chart per scenario
    scen_names = []
    reused_vals = []
    for s in ['Residence','Celebrations','Discoveries']:
        info = sim_results.get(s, {})
        scen_names.append(s)
        reused_vals.append(info.get('reused_kg', 0))

    plt.figure(figsize=(7,4))
    plt.bar(scen_names, reused_vals)
    plt.ylabel('Reused (kg)')
    plt.title('Reused Material per Scenario')
    plt.savefig(f"{out_prefix}_bar.png", bbox_inches='tight')
    plt.close()
