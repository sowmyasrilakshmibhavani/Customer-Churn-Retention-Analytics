"CREATE OR REPLACE VIEW public.vw_churn_overview AS  SELECT count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage,
    round(avg(""MonthlyCharges"")::numeric, 2) AS avg_monthly_charges,
    round(sum(""MonthlyCharges"")::numeric, 2) AS total_monthly_revenue
   FROM customer_churn;;"
"CREATE OR REPLACE VIEW public.vw_contract_analysis AS  SELECT ""Contract"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""Contract"";;"
"CREATE OR REPLACE VIEW public.vw_customer_demographics AS  SELECT gender,
    ""SeniorCitizen"",
    ""Partner"",
    ""Dependents"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY gender, ""SeniorCitizen"", ""Partner"", ""Dependents"";;"
"CREATE OR REPLACE VIEW public.vw_customer_revenue_segments AS  SELECT
        CASE
            WHEN ""TotalCharges""::numeric >= 5000::numeric THEN 'High Value'::text
            WHEN ""TotalCharges""::numeric >= 2000::numeric THEN 'Medium Value'::text
            ELSE 'Low Value'::text
        END AS revenue_segment,
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage,
    round(sum(""TotalCharges""::numeric), 2) AS total_revenue
   FROM customer_churn
  GROUP BY (
        CASE
            WHEN ""TotalCharges""::numeric >= 5000::numeric THEN 'High Value'::text
            WHEN ""TotalCharges""::numeric >= 2000::numeric THEN 'Medium Value'::text
            ELSE 'Low Value'::text
        END);;"
"CREATE OR REPLACE VIEW public.vw_device_protection_analysis AS  SELECT ""DeviceProtection"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""DeviceProtection"";;"
"CREATE OR REPLACE VIEW public.vw_final_churn_risk AS  SELECT ""customerID"",
    ""Contract"",
    tenure,
    ""MonthlyCharges"",
    ""TotalCharges"",
    ""Churn"",
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 'Already Churned'::text
            WHEN ""Contract"" = 'Month-to-month'::text AND tenure <= 12 THEN 'High Risk'::text
            WHEN ""Contract"" = 'Month-to-month'::text AND tenure <= 24 THEN 'Medium Risk'::text
            WHEN ""Contract"" = 'Month-to-month'::text THEN 'Low Risk'::text
            ELSE 'Lower Risk'::text
        END AS churn_risk_category
   FROM customer_churn;;"
"CREATE OR REPLACE VIEW public.vw_internet_service_analysis AS  SELECT ""InternetService"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""InternetService"";;"
"CREATE OR REPLACE VIEW public.vw_monthly_revenue_analysis AS  SELECT tenure AS customer_tenure_months,
    count(*) AS total_customers,
    round(sum(""MonthlyCharges"")::numeric, 2) AS total_monthly_revenue,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN ""MonthlyCharges""
            ELSE 0::double precision
        END)::numeric, 2) AS churned_monthly_revenue,
    round(sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN ""MonthlyCharges""
            ELSE 0::double precision
        END)::numeric, 2) AS retained_monthly_revenue
   FROM customer_churn
  GROUP BY tenure;;"
"CREATE OR REPLACE VIEW public.vw_online_backup_analysis AS  SELECT ""OnlineBackup"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""OnlineBackup"";;"
"CREATE OR REPLACE VIEW public.vw_online_security_analysis AS  SELECT ""OnlineSecurity"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""OnlineSecurity"";;"
"CREATE OR REPLACE VIEW public.vw_payment_analysis AS  SELECT ""PaymentMethod"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""PaymentMethod"";;"
"CREATE OR REPLACE VIEW public.vw_revenue_at_risk AS  SELECT count(*) AS total_customers,
    sum(""MonthlyCharges"") AS total_monthly_revenue,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN ""MonthlyCharges""
            ELSE 0::double precision
        END) AS churned_monthly_revenue,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN ""MonthlyCharges""
            ELSE 0::double precision
        END) AS retained_monthly_revenue,
    round((sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN ""MonthlyCharges""
            ELSE 0::double precision
        END) * 100.0::double precision / NULLIF(sum(""MonthlyCharges""), 0::double precision))::numeric, 2) AS revenue_at_risk_percentage
   FROM customer_churn;;"
"CREATE OR REPLACE VIEW public.vw_streaming_movies_analysis AS  SELECT ""StreamingMovies"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""StreamingMovies"";;"
"CREATE OR REPLACE VIEW public.vw_streaming_tv_analysis AS  SELECT ""StreamingTV"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""StreamingTV"";;"
"CREATE OR REPLACE VIEW public.vw_tech_support_analysis AS  SELECT ""TechSupport"",
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY ""TechSupport"";;"
"CREATE OR REPLACE VIEW public.vw_tenure_analysis AS  SELECT
        CASE
            WHEN tenure >= 0 AND tenure <= 12 THEN '0-12 Months'::text
            WHEN tenure >= 13 AND tenure <= 24 THEN '13-24 Months'::text
            WHEN tenure >= 25 AND tenure <= 36 THEN '25-36 Months'::text
            WHEN tenure >= 37 AND tenure <= 48 THEN '37-48 Months'::text
            WHEN tenure >= 49 AND tenure <= 60 THEN '49-60 Months'::text
            ELSE '61-72 Months'::text
        END AS tenure_group,
    count(*) AS total_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END) AS churned_customers,
    sum(
        CASE
            WHEN ""Churn"" = 'No'::text THEN 1
            ELSE 0
        END) AS retained_customers,
    round(sum(
        CASE
            WHEN ""Churn"" = 'Yes'::text THEN 1
            ELSE 0
        END)::numeric * 100.0 / count(*)::numeric, 2) AS churn_rate_percentage
   FROM customer_churn
  GROUP BY (
        CASE
            WHEN tenure >= 0 AND tenure <= 12 THEN '0-12 Months'::text
            WHEN tenure >= 13 AND tenure <= 24 THEN '13-24 Months'::text
            WHEN tenure >= 25 AND tenure <= 36 THEN '25-36 Months'::text
            WHEN tenure >= 37 AND tenure <= 48 THEN '37-48 Months'::text
            WHEN tenure >= 49 AND tenure <= 60 THEN '49-60 Months'::text
            ELSE '61-72 Months'::text
        END);;"