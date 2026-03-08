import mpc
import agent
import parser
import numpy as np

if __name__ == "__main__":
    # 1. Initialize Components
    control_agent = agent.ClaudeAgent(api_key="sk-ant-...")
    solver = mpc.MPCSolver(dt=0.1)

    # 2. Get Strategy from Claude
    raw_json = control_agent.get_maneuver_plan("Fly to 10 meters quickly but smoothly.")
    plan = parser.ManeuverParser.parse(raw_json)

    if plan:
        # 3. Run the Control Loop for the specified Simulation Time
        current_state = np.array([0.0, 0.0]) # [pos, vel]
        num_steps = int(plan['t_sim'] / solver.dt)
        
        print(f"Starting {plan['t_sim']}s maneuver to target {plan['target']}...")
        
        for step in range(num_steps):
            # Run MPC Solve
            accel = solver.compute_step(
                current_state, 
                plan['target'][0], # Simplified to 1D for this example
                plan['q_p'], 
                plan['r_c'], 
                plan['v_max']
            )
            
            # Apply to Simulator (or mock state update)
            current_state = solver.A @ current_state + solver.B @ accel
            
            if step % 10 == 0:
                print(f"Time: {step*0.1:.1f}s | Pos: {current_state[0]:.2f}m")