import AppLayout from "../../../components/layout/AppLayout";

const tasks = [
  { title: "Complete Linux file permissions lab", due: "Today", priority: "High" },
  { title: "Review Docker notes", due: "Tomorrow", priority: "Medium" },
  { title: "Practice shell scripting challenge", due: "This Week", priority: "Low" },
];

export default function TasksPage() {
  return (
    <AppLayout
      title="Tasks"
      subtitle="Track pending learning activities"
    >
      <div className="dashboard-panel">
        <h2>Task List</h2>

        <div className="table-wrap">
          <table className="data-table">
            <thead>
              <tr>
                <th>Task</th>
                <th>Due</th>
                <th>Priority</th>
              </tr>
            </thead>
            <tbody>
              {tasks.map((task) => (
                <tr key={task.title}>
                  <td>{task.title}</td>
                  <td>{task.due}</td>
                  <td>{task.priority}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </AppLayout>
  );
}