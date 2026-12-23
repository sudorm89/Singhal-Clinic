const menuButton = document.querySelector('.menu-toggle');
const nav = document.querySelector('.main-nav');

menuButton?.addEventListener('click', () => {
  const isOpen = nav.classList.toggle('open');
  menuButton.setAttribute('aria-expanded', String(isOpen));
  menuButton.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
});

nav?.querySelectorAll('a').forEach((link) => {
  link.addEventListener('click', () => {
    nav.classList.remove('open');
    menuButton?.setAttribute('aria-expanded', 'false');
    menuButton?.setAttribute('aria-label', 'Open navigation');
  });
});

document.querySelector('#year').textContent = new Date().getFullYear();

const appointmentForm = document.querySelector('#appointment-form');
const visitDate = appointmentForm?.querySelector('[name="visit_date"]');

if (visitDate) {
  const now = new Date();
  now.setMinutes(now.getMinutes() - now.getTimezoneOffset());
  visitDate.min = now.toISOString().slice(0, 10);
}

appointmentForm?.addEventListener('submit', (event) => {
  event.preventDefault();
  const details = new FormData(appointmentForm);
  const message = [
    'Hello Singhal Clinic, I would like to enquire about an appointment.',
    `Name: ${details.get('name')}`,
    `Mobile: ${details.get('mobile')}`,
    `Enquiry: ${details.get('reason')}`,
    details.get('visit_date') ? `Preferred date: ${details.get('visit_date')}` : '',
  ].filter(Boolean).join('\n');
  window.open(
    `https://wa.me/917827026512?text=${encodeURIComponent(message)}`,
    '_blank',
    'noopener,noreferrer',
  );
});

const liveStatus = document.querySelector('#clinic-live-status');

function formatClinicTime(totalMinutes) {
  const hours24 = Math.floor(totalMinutes / 60);
  const minutes = String(totalMinutes % 60).padStart(2, '0');
  const hours12 = hours24 % 12 || 12;
  return `${hours12}:${minutes} ${hours24 >= 12 ? 'pm' : 'am'}`;
}

function updateClinicStatus() {
  if (!liveStatus) return;
  const label = liveStatus.querySelector('b');

  try {
    const parts = new Intl.DateTimeFormat('en-GB', {
      timeZone: 'Asia/Kolkata',
      weekday: 'short',
      hour: '2-digit',
      minute: '2-digit',
      hourCycle: 'h23',
    }).formatToParts(new Date());
    const values = Object.fromEntries(parts.map((part) => [part.type, part.value]));
    const weekdays = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
    const dayIndex = weekdays.indexOf(values.weekday);
    const minuteOfDay = Number(values.hour) * 60 + Number(values.minute);
    const hours = dayIndex === 0 ? [[540, 810]] : [[510, 810], [1020, 1230]];
    const openInterval = hours.find(([start, end]) => minuteOfDay >= start && minuteOfDay < end);

    if (openInterval) {
      label.textContent = `Open now · closes ${formatClinicTime(openInterval[1])}`;
      liveStatus.classList.add('is-open');
      liveStatus.classList.remove('is-closed');
      return;
    }

    const laterInterval = hours.find(([start]) => start > minuteOfDay);
    if (laterInterval) {
      const isBreak = hours.length > 1 && minuteOfDay >= hours[0][1];
      label.textContent = isBreak
        ? `Closed for break · opens ${formatClinicTime(laterInterval[0])}`
        : `Opens today · ${formatClinicTime(laterInterval[0])}`;
    } else {
      let daysAhead = 1;
      let nextDay = (dayIndex + daysAhead) % 7;
      while (nextDay === 0 && daysAhead > 1) {
        daysAhead += 1;
        nextDay = (dayIndex + daysAhead) % 7;
      }
      const nextOpening = nextDay === 0 ? 540 : 510;
      const dayText = daysAhead === 1 ? 'tomorrow' : weekdays[nextDay];
      label.textContent = `Closed · opens ${dayText} ${formatClinicTime(nextOpening)}`;
    }
    liveStatus.classList.add('is-closed');
    liveStatus.classList.remove('is-open');
  } catch {
    label.textContent = 'Call to confirm today’s hours';
    liveStatus.classList.remove('is-open');
    liveStatus.classList.add('is-closed');
  }
}

updateClinicStatus();
window.setInterval(updateClinicStatus, 60_000);

document.querySelector('#print-visit-checklist')?.addEventListener('click', () => window.print());

const copyAddressButton = document.querySelector('#copy-clinic-address');
copyAddressButton?.addEventListener('click', async () => {
  const copyLabel = copyAddressButton.querySelector('[data-copy-label]');
  const originalLabel = copyLabel.textContent;
  const address = copyAddressButton.dataset.address;

  try {
    await navigator.clipboard.writeText(address);
  } catch {
    const temporaryField = document.createElement('textarea');
    temporaryField.value = address;
    temporaryField.style.position = 'fixed';
    temporaryField.style.opacity = '0';
    document.body.append(temporaryField);
    temporaryField.select();
    document.execCommand('copy');
    temporaryField.remove();
  }

  copyLabel.textContent = 'Address copied';
  window.setTimeout(() => { copyLabel.textContent = originalLabel; }, 1800);
});
