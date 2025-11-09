// Load Mass Times
fetch('mass_times.json')
  .then(res => res.json())
  .then(times => {
    const list = document.getElementById('mass-list');
    if(list){
      list.innerHTML = times.map(t => `<li><strong>${t.day}:</strong> ${t.time}</li>`).join('');
    }
  });

// Load Events
fetch('events.json')
  .then(res => res.json())
  .then(events => {
    const list = document.getElementById('events-list');
    if(list){
      list.innerHTML = events.map(event => `
        <li>
          <strong>${event.title}</strong> (${event.date})<br>
          ${event.description} 
          <a href="https://www.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(event.title)}&dates=${event.date.replace(/-/g,'')}T090000Z/${event.date.replace(/-/g,'')}T100000Z" target="_blank">Add to Calendar</a>
        </li>
      `).join('');
    }
  });
