from pyscript import display, document

def general_weighted_average(e):
    # clear outputs
    display("", target="student_info")
    display("", target="summary")
    display("", target="output")

    # get inputs
    first_name = document.getElementById("first_name").value
    last_name = document.getElementById("last_name").value

    science = float(document.getElementById("science").value)
    math = float(document.getElementById("math").value)
    english = float(document.getElementById("english").value)
    filipino = float(document.getElementById("filipino").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]
    grades = [science, math, english, filipino, ict, pe]
    units = (5, 5, 5, 3, 2, 1)

    # compute GWA
    weighted_sum = sum(grades[i] * units[i] for i in range(len(units)))
    gwa = weighted_sum / sum(units)

    # STUDENT INFO (clean)
    student_info_html = f"""
    <p><strong>Name:</strong> {first_name} {last_name}</p>
    """

    # SUMMARY (clean list)
    summary_html = "<ul class='list-group'>"
    for subject, grade in zip(subjects, grades):
        summary_html += f"""
        <li class="list-group-item d-flex justify-content-between">
            <span>{subject}</span>
            <span><strong>{grade:.0f}</strong></span>
        </li>
        """
    summary_html += "</ul>"

    # RESULT (highlighted)
    result_html = f"""
    <p class="fs-5">
        Your General Weighted Average is:
        <span class="fw-bold text-success">{gwa:.2f}</span>
    </p>
    """

    display(student_info_html, target="student_info")
    display(summary_html, target="summary")
    display(result_html, target="output")



