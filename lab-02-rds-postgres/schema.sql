CREATE TABLE lab_notes (
    id         serial PRIMARY KEY,
    note       text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);

INSERT INTO lab_notes (note) VALUES
    ('hello from RDS'),
    ('my first managed database');

SELECT * FROM lab_notes;
