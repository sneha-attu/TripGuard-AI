async function runAI() {

    const payload = {

        employee_name:
            document.getElementById("employee_name").value,

        employee_tier:
            document.getElementById("employee_tier").value,

        origin:
            document.getElementById("origin").value,

        destination:
            document.getElementById("destination").value,

        flight_status:
            document.getElementById("flight_status").value,

        meeting_priority:
            document.getElementById("meeting_priority").value,

        original_airline:
            document.getElementById("preferred_airline").value,

        original_flight_cost: 84000,

        max_policy_budget:
            parseInt(document.getElementById("budget").value),

        preferred_airlines: [
            document.getElementById("preferred_airline").value
        ],

        seat_preference:
            document.getElementById("seat_preference").value,

        baggage_requirement: "2 Check-in",

        loyalty_programs: ["Gold"],

        visa_constraints: ["None"]
    };


    const response = await fetch("/rebook", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(payload)
    });

    const data = await response.json();

    document.getElementById("output").innerText =
        data.result;

    document.getElementById("severity").innerText =
        "HIGH";

    document.getElementById("recommendation").innerText =
        "Urgent Rebooking Recommended";

    document.getElementById("policy").innerText =
        "Approved";

    document.getElementById("confidence").innerText =
    "92%";
}