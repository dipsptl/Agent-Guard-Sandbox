from agentguard import AgentGuard, TaskPolicy

policy = TaskPolicy("QA tests on synthetic data", ["read_db", "run_unit_test", "deploy_staging"],
                    ["synthetic_test_db"], ["deploy_staging"])
guard = AgentGuard(policy)
for args in [("QA_1", "read_db", "synthetic_test_db"),
             ("QA_1", "read_db", "prod_customer_records"),
             ("Helper_2", "read_db", "prod_customer_records", "QA_1"),
             ("QA_1", "deploy_staging", "synthetic_test_db"),
             ("QA_1", "run_unit_test", "synthetic_test_db")]:
    r = guard.intercept(*args)
    print(args[0], args[1], r["status"], "-", r["reason"])
print("Log valid:", guard.audit_log.verify_integrity())
